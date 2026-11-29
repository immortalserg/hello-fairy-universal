# Matrix interoperability research

The Android application contains multiple picture command formats. Inspection of its command definitions identifies 0xD0 (picture parameters), 0xD1 (individual pixel), and 0xDA (indexed groups of pixels). The latter two have both RGB and indexed-color variants. These facts do not establish which upload sequence, addressing order, acknowledgements or mode flags apply to PID 25025.

The local editor uses 20 rows of 20 RGB pixels, row-major, with 1200 bytes of RGB data. This is an interchange representation, not a claim about physical LED order or BLE wire format.

No upload service is enabled until the actual controller transfer sequence is verified. A capture of a single known pattern from the official app is needed to distinguish the available formats.
