# Depth-state-greenhouse-gas framework

Companion code and editable figures for **Water depth reshapes freshwater greenhouse-gas responses to global change**.

## Reproduce Figure 3

```shell
python -m pip install -r requirements.txt
python Figure_3.py
```

The script writes Figure_3.pdf, Figure_3.svg and Figure_3.png beside itself. Figures 1 and 2 are supplied as editable SVG artwork.

## Scientific design

Figure 3 compares a common heat, nutrient or nitrate pulse across constant low water and initially higher water followed by drawdown. Each response is exchange in a perturbed column minus exchange in a control following the same depth history. Supporting Information Table S1 documents the assumptions, dimensionless parameters, empirical context and tests.

The illustrative calculation represents heat storage, carbon fixation and mineralization, methane production and partitioning between dissolved and free-gas stores, bubble release and dissolution, methane oxidation, nitrate delivery and N2O formation and reduction. Withdrawal exports dissolved constituents and heat from the changing water column. Smooth input pulses have unit time integral. Positive responses indicate greater release or weaker uptake.

An explicit time-step inventory update is paired with cumulative flux integration using the same left-edge convention. Assertions check compartment and whole-scenario balances, the signs of CO2 responses, attenuated and delayed warming under deeper water, delayed methane release and smaller cumulative CH4 and N2O responses in the illustrated deeper history. These are dimensionless conditional calculations with prescribed parameters. Their empirical evaluation is set out in Supporting Information Tables S1 and S3.

Cumulative response is the area above zero minus the area below zero. Each gas has its own vertical scale, shared by the two water-depth histories. The three gas rows illustrate different applied disturbances.

## Reproduce the table-of-contents graphic

```shell
python ToC_Graphic.py
```

This script draws original conceptual artwork at 55 mm by 50 mm. Labels use 10-point type at that size. It produces PDF, editable SVG and 600-dpi PNG files. The graphic uses a submerged sediment–water cross-section to connect water-level change, light and heat input, nutrient supply, oxygen renewal, reactions, gas storage and atmospheric exchange. Outlined sediment cavities and rising bubbles denote methane free gas. Arrows identify pathways; their widths do not quantify rates or impose a universal emission direction. The artwork contains no numerical response data.

## Files

* Figure_3.py contains the calculations, parameters, checks and plotting code.
* Figure_1.svg and Figure_2.svg contain the current editable artwork.
* Figure_3.svg is the current editable output.
* ToC_Graphic.py and ToC_Graphic.svg provide the conceptual table-of-contents artwork and its source.
* requirements.txt lists NumPy and Matplotlib dependencies.
* CITATION.cff supplies citation metadata. LICENSE supplies the MIT License.

Repository: https://github.com/geochem1222/ds-ghg-framework
