# Tasks

## 1. Reference playbook

- [ ] 1.1 Write `references/ble-reverse-engineering.md` covering passive BLE capture (Android HCI snoop log, nRF sniffer, Wireshark `btatt` filter), GATT enumeration, app decompilation (jadx/apktool) as a fallback with legal/ToS caveats, handshake replay, and porting to a custom component, and verify the document states passive capture is preferred and that decompilation requires stating the legal caveat first
- [ ] 1.2 Update `SKILL.md` to reference `references/ble-reverse-engineering.md` from the "author it yourself" path and verify the reference is listed in the references index

## 2. Helper script

- [ ] 2.1 Implement `scripts/ble_scan.py` (bleak-based GATT services/characteristics enumeration with read/write/notify flags) and verify `python3 scripts/ble_scan.py --help` exits 0 and it reports a clear error when `bleak` is missing or no BLE adapter is present

## 3. Component scaffold

- [ ] 3.1 Add `templates/custom-component/ble/` scaffold (manifest.json, `__init__.py`, `const.py`, and a sensor platform using Home Assistant's native Bluetooth integration) and verify the Python files parse with `python3 -m py_compile`

## 4. Integration verification

- [ ] 4.1 Run a dry-run of the playbook against a hypothetical BLE thermometer (enumerate GATT, recover handshake, replay) with no device present and verify the produced steps apply offline validation and mark live capture, decompilation, and replay as unverified
