# Depth-state-greenhouse-gas framework

Companion materials for the Perspective **Water depth reshapes freshwater greenhouse-gas responses to global change**, prepared for Global Change Biology.

Water-depth histories influence heat and light exposure, oxidant supply, gas production and consumption, storage and atmospheric exchange. The manuscript develops a conceptual depth-state-greenhouse-gas framework and conditional comparisons for CO₂, CH₄ and N₂O.

## Current materials

| File | Purpose |
| --- | --- |
| `Figure_3.py` | Prescribed scenario trajectories, cumulative integrals and PDF/SVG/PNG export for Figure 3 |
| `Figure_1.svg` | Editable source of Figure 1 |
| `Figure_2.svg` | Editable source of Figure 2 |
| `Figure_3.svg` | Current editable Figure 3 export |
| `requirements.txt` | Python dependencies for Figure 3 |
| `CITATION.cff` | Citation metadata |
| `LICENSE` | MIT License |

## Reproduce Figure 3

Run from the repository root in a Python environment with NumPy and Matplotlib:

```shell
python -m pip install -r requirements.txt
python Figure_3.py
```

The script writes `Figure_3.pdf`, `Figure_3.svg` and `Figure_3.png` beside itself. SVG text remains editable. Figures 1 and 2 are supplied as editable SVG artwork.

## Scenario design

Each scenario compares disturbance-minus-control exchange under two water-depth histories, a constant lower level and an initially higher level followed by drawdown. Within each history, the disturbed column and its control follow the same water-level trajectory. Positive responses indicate greater release or weaker uptake. Supporting Information Table S2 provides scenario assumptions, empirical context and discriminating tests.

Figure 3b specifies a nutrient-pulse scenario in which enhanced fixation dominates under lower water, while delayed mineralization outweighs fixation under initially higher water. Figure 3c specifies a heat-pulse scenario with delayed methane release during drawdown. Its storage branch and constant-depth reference have equal cumulative exchange. An additional oxidation branch has lower cumulative exchange. Figure 3d specifies a nitrate-pulse scenario with a smaller N₂O response under initially deeper water as reduction to N₂ increases.

Smooth pulse functions prescribe the flux trajectories. Trapezoidal integration calculates cumulative responses in arbitrary within-gas units. Vertical scales are specific to each gas and row. The script checks the signs and cumulative relationships underlying these comparisons. These checks establish the intended scenario arithmetic. Empirical tests follow the measurements and comparisons in Supporting Information Tables S2 and S3.

## Citation and reuse

The default branch contains the current GCB submission materials. The repository address is https://github.com/geochem1222/ds-ghg-framework. `CITATION.cff` supplies citation metadata. Code and artwork are distributed under the MIT License.
