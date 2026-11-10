# GridCore Dot Lattice & Vector-to-Bitmap (V2B) Specification

**Version**: 1.0.0  
**Authority**: Wizard (System Architect / Canonical Standards)  
**Status**: Canonical Standard (Layer 0 Base Canon)  
**Single Source of Truth**: `~/Public/global-knowledge/standards/GRIDCORE-STANDARDS.json`

---

## 1. Geometric Invariant: The Atomic Dot

All GridCore 2D rendering, mosaic mapping, typography, and sprite blitting are anchored on a single atomic invariant:

$$\mathbf{1\text{ dot}} = 4\times 4\text{ device pixels}$$

This unit represents the greatest common divisor ($\gcd$) of standard font widths (8px, 12px) and font heights (8px, 16px, 20px). It ensures zero sub-pixel shearing or anti-aliasing artifacts when scaling or quantizing across retro and high-DPI displays.

---

## 2. Cell Registers & Pitches

| Register | Dimensions (Dots) | Dimensions (Pixels) | Aspect Ratio | Primary Target |
|---|---|---|---|---|
| **Dot** | $1\times 1$ | $4\times 4$ | 1:1 | Atomic coordinate step |
| **Square Cell** | $2\times 2$ | $8\times 8$ | 1:1 | Gaming, Nethack, roguelike, retro tilemaps |
| **Tall Cell** | $3\times 5$ | $12\times 20$ | 3:5 | Teletext Mode 7, Prose longform reading |
| **Super Cell** | $6\times 10$ | $24\times 40$ | 3:5 | Universal column/row pitch container |

### Super Cell Invariant
A single **Super Cell** ($24\times 40\text{ px}$) harmonizes square and tall grids:
- Accommodates exactly **$3\times 5$ Square Cells** ($3 \times 8\text{ px} = 24\text{ px}$; $5 \times 8\text{ px} = 40\text{ px}$).
- Accommodates exactly **$2\times 2$ Tall Cells** ($2 \times 12\text{ px} = 24\text{ px}$; $2 \times 20\text{ px} = 40\text{ px}$).
- **Column Pitch**: 24 px (6 dots). 3 square columns equal 2 tall columns (3:2 ratio).
- **Row Pitch**: 40 px (10 dots). 5 square rows equal 2 tall rows (5:2 ratio).

---

## 3. Teletext Screen Layout

- **Columns**: 40 characters
- **Rows**: 25 lines
- **Total Resolution**: $480\times 500\text{ pixels}$
- **Aspect Ratio**: Traditional 4:3 broadcast display format.
- **Mosaic Matrix (G1)**: $2\times 3$ block mosaic sub-pixels per character cell. Each sub-pixel is $6\times 6.67\text{ px}$ ($1.5\times 1.67\text{ dots}$). 64 graphic characters mapped to Unicode Teletext block symbols (`U+1FB00` to `U+1FB3F`).

---

## 4. Vector-to-Bitmap (V2B) Quantizer Pipeline

Vector curves and SVG paths are snapped and quantized to the dot lattice using three algorithms:

1. **Lattice Snapping**: Snaps arbitrary floating-point 2D coordinates and SVG path `d="..."` commands (`M`, `L`, `C`, `Q`, `Z`) to nearest dot step ($4\text{ px}$) boundaries.
2. **Teletext G1 Quantization**: Renders SVG geometry into a $40\times 25$ character grid, mapping each cell's sub-pixel raster to its canonical G1 Teletext character code.
3. **BOB Blitter Rasterization**: Generates Amiga-inspired Blitter Objects (BOBs) with planar mask bitplanes and bounding boxes snapped to whole $8\times 8$ or $16\times 16$ tile registers.

---

## 5. REST API Endpoints (uCore)

- `GET  /api/vector/lattice/spec`: Read-only JSON definition of the Dot Lattice.
- `POST /api/vector/quantize/lattice`: Snap coordinates or SVG paths to the dot lattice.
- `POST /api/vector/quantize/teletext-g1`: Quantize vector graphics into 40x25 Teletext Mode 7 lines.
- `POST /api/vector/quantize/bob`: Quantize vector graphics into BOB blitter sprite definitions.
