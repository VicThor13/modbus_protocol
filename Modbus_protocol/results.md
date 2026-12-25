# Experimental Evidence

Source: `pcaps/modbus_report.pcap`, TCP port 5020. One request per scenario.

## Hex Dump Analysis

| Scenario | Request | Response |
| :--- | :--- | :--- |
| Read 5 registers | `00 01 00 00 00 06 00 03 00 00 00 05` | `00 01 00 00 00 0d 00 03 0a ff ff 00 16 00 16 00 16 00 16` |
| Read 1000 registers | `00 02 00 00 00 06 00 03 00 00 03 e8` | `00 02 00 00 00 03 00 83 03` |
| Write register 999 | `00 03 00 00 00 06 00 06 03 e7 00 01` | `00 03 00 00 00 03 00 86 02` |
| Write 65535 to register 0 | `00 04 00 00 00 06 00 06 00 00 ff ff` | `00 04 00 00 00 06 00 06 00 00 ff ff` |

- `83` and `86` are the function codes `03` and `06` plus `80`: the server reports an error.
- The last byte is the exception code: `03` Illegal Data Value, `02` Illegal Data Address.
- The last response repeats the request: the write was accepted.

## Response Times

0.19 ms, 0.27 ms, 0.12 ms and 0.15 ms, in the order of the table. With a single request each, no mean or jitter can be given.
