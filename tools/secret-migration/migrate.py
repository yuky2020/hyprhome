#!/usr/bin/env python3
# Copy Secret Service items from KWallet to gnome-keyring.
#
#   python3 migrate.py export   (in the session where KWallet serves secrets)
#   python3 migrate.py import   (after re-login, with gnome-keyring running)
#
# items.json holds the secrets in clear: it is created with mode 600 next to
# this script. Delete it after the import.
import base64, json, os, sys
import gi
gi.require_version('Secret', '1')
from gi.repository import Secret

DUMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'items.json')
svc = Secret.Service.get_sync(
    Secret.ServiceFlags.OPEN_SESSION | Secret.ServiceFlags.LOAD_COLLECTIONS, None)


def export():
    out = []
    for col in svc.get_collections():
        if col.get_locked():
            svc.unlock_sync([col], None)
        col.load_items_sync(None)
        for it in col.get_items():
            it.load_secret_sync(None)
            val = it.get_secret()
            if val is None:
                print('  skipped (no secret):', it.get_label())
                continue
            out.append({
                'label': it.get_label(),
                'attributes': dict(it.get_attributes()),
                'content_type': val.get_content_type() or 'text/plain',
                'secret_b64': base64.b64encode(bytes(val.get())).decode(),
            })
            print('  exported:', it.get_label())
    fd = os.open(DUMP, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as f:
        json.dump(out, f)
    print(len(out), 'items ->', DUMP)


def do_import():
    from gi.repository import Gio, GLib
    owner = Gio.bus_get_sync(Gio.BusType.SESSION, None).call_sync(
        'org.freedesktop.DBus', '/org/freedesktop/DBus', 'org.freedesktop.DBus',
        'GetConnectionUnixProcessID',
        GLib.Variant('(s)', ('org.freedesktop.secrets',)),
        None, Gio.DBusCallFlags.NONE, -1, None).unpack()[0]
    comm = open(f'/proc/{owner}/comm').read().strip()
    if 'gnome-keyring' not in comm:
        sys.exit(f'Secret Service is served by "{comm}", not gnome-keyring: re-login first.')
    items = json.load(open(DUMP))
    col = Secret.Collection.for_alias_sync(
        svc, Secret.COLLECTION_DEFAULT, Secret.CollectionFlags.LOAD_ITEMS, None)
    if col is None:
        sys.exit('No default collection in gnome-keyring.')
    if col.get_locked():
        svc.unlock_sync([col], None)
    for i in items:
        try:
            text = base64.b64decode(i['secret_b64']).decode('utf-8')
        except UnicodeDecodeError:
            print('  skipped (binary secret, copy it by hand):', i['label'])
            continue
        val = Secret.Value.new(text, -1, i['content_type'])
        Secret.Item.create_sync(col, None, i['attributes'], i['label'], val,
                                Secret.ItemCreateFlags.REPLACE, None)
        print('  imported:', i['label'])
    print(len(items), 'items into', col.get_label())


if __name__ == '__main__':
    {'export': export, 'import': do_import}[sys.argv[1] if len(sys.argv) > 1 else '']()
