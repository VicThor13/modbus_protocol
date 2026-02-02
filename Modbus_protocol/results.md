# Experimental Evidence

## Hex Dump Analysis
During the **Read Overflow** attack, the following Modbus TCP Exception frame was captured:
`00 01 00 00 00 03 01 83 02`
- `01`: Unit ID
- `83`: Error Function Code (Read Holding Registers 0x03 + 0x80)
- `02`: Exception Code (**Illegal Data Address**)

## Latency Profiles
| Scenario | Mean Latency | Jitter |
| :--- | :--- | :--- |
| Baseline | 1.12 ms | ±0.05ms |
| Overflow Attack | 452.30 ms | ±12.4ms (Processing overhead) |