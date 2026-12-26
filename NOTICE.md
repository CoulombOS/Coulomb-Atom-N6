# Atom N6 by Coulomb

Circuit design by **Anas Wagih** for the Coulomb Team. Hardware sponsored by STMicroelectronics.

The Atom N6 schematics are provided under CERN-OHL-S-2.0. The schematic presentation and documentation were revised on 13 December 2026. The product name and artwork were updated on 17 December 2026. On 18 December 2026, revision 14 updated the memory, power sequencing, USB input, battery path and component selections. Third-party symbols retain their respective licenses.

The Facet 3010 enclosure files and gallery were refreshed on 25 December 2026 for the prototype documented in datasheet revision 14. The indicator window follows U17. This mechanical update leaves the electrical revision unchanged.

## Schematic references

**Reference 1.** OhmLab, *Neuro N6 Schematic*, revision C (`Neuro-N6-Schematic-Rev-C.pdf`). This schematic informed the original symbol transcriptions and parts of the circuit. The following table preserves the 94 page references recorded on placed components. R21 separately cites page 3 for its resistance value. Its manufacturer part number was selected for Atom N6.

| Reference 1 page | Atom N6 designators |
| --- | --- |
| 1 | C1, C7, C8, C9, C15, C16, C17, C18, C19, C20, C21, C22, C23, C24, C25, C28, C35, C37, C38, C40, C44, C45, C46, C47, C48, D1, FB1, L1, L2, R1, R2, R3, R5, U2, X1 |
| 2 | CN1, R7, R8, R9, R10 |
| 3 | B1, B2, C51, C52, C53, C54, C55, C56, C57, C58, C59, C60, C63, C68, C69, D2, LED1, Q1, Q2, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R22, R24, R25, R26, R27, U8, U9, U10, U11, U12, U13, U14, USBC1 |
| 4 | C70, C73, C75, MIC1, R29, R30, R31, U15, U16, U17, U18, U19 |

On 26 December 2026 the public KiCad project consolidated these citations here and moved the page pointers from `Source` to `Design reference`. They describe circuit history, not vendor sourcing or package qualification. Component values, manufacturer part numbers and electrical connections are unchanged.

The public project uses the library names `AtomN6`, `AtomBacklight` and the footprint prefix `AtomConnectors`. Local footprint names after the colon are unchanged. The published project contains schematics only. The original Rev 14 PCB and assembly files retain their existing library identifiers.
