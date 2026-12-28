# Non-metallic mineral magnetic separation guide

A working reference for mining, ceramic, and non-metallic mineral engineers who need to decide whether a wet or a dry magnetic separation route fits a material, what magnetic separation can and cannot change, and how slurry concentration relates to slurry density.

Prepared by FOSHAN POWTECH TECHNOLOGY COMPANY LIMITED (POWTECH / PTMS), Foshan, Guangdong, China.

This repository is a technical reference. It does not state a separation result for any ore that has not been tested.

## Contents

| Path | What it is |
| --- | --- |
| [docs/bauxite-wet-pilot-test-workflow.md](docs/bauxite-wet-pilot-test-workflow.md) | Five-step wet magnetic separation pilot-test workflow for bauxite, in process order |
| [tools/slurry_density_calculator.py](tools/slurry_density_calculator.py) | Python 3 command-line converter between slurry solids concentration by weight and slurry density |

## Wet and dry magnetic separation

Use this table as a starting point for choosing a test route. The route that fits a plant still depends on moisture, particle size, and how the iron minerals are locked in the feed. Confirm it with a laboratory test on the sample.

| Material | Wet magnetic separation | Dry magnetic separation |
| --- | --- | --- |
| Kaolin | Usual route when the kaolin is already a slurry, or is dispersed in water, so fine magnetic particles can be carried through a slurry separator. | Considered for dry kaolin powder when the powder can be fed evenly and is not damp or sticky. |
| Quartz / silica sand | Used when the sand is processed as a slurry and the magnetic minerals are fine or attached to particle surfaces. | Common for dry sand and dry silica powder, where a dry electromagnetic separator can treat the free-flowing feed. |
| Feldspar | Used on feldspar slurry, including ceramic body preparation, when iron minerals are fine. | Used on dry feldspar powder. Published dry models include PT20A600 and PT25A600. |
| Bauxite | Used after wet grinding, when the ground bauxite is a slurry and magnetic iron minerals are to be removed before later steps such as dewatering. See the [bauxite pilot-test workflow](docs/bauxite-wet-pilot-test-workflow.md). | Not the usual laboratory route for a bauxite slurry. A dry test is only relevant if the feed is a dry powder. |
| Ceramic glaze or body slurry | The feed is already a slurry, so wet electromagnetic slurry separation is the matching method. | Dry separation does not apply to a glaze or body slurry. Dry powder separators are for dry ceramic powders, not for slurry. |

Wet equipment reference: [electromagnetic slurry magnetic separator Type 1000](https://www.powtechina.com/products/wet-slurry-magnetic-separators/electromagnetic-slurry-magnetic-separator-type-1000/).

Dry equipment reference: [dry powder separator PT20A600](https://www.dellamagnet.com/products/dry/dry-powder-separator-pt20a600/).

## What magnetic separation does not do

- Magnetic separation does **not** remove SiO₂. If other minerals are removed, SiO₂ can rise slightly because it is concentrated in the remaining product.
- Titanium reduction (TiO₂) is **not** promised.
- The iron-removal result depends on how the iron-bearing minerals occur in the raw ore: liberated particles, locked particles, and weakly magnetic minerals do not respond in the same way.
- Any cited test figure is valid only for the sample that was tested, as received. The result for another ore is confirmed by the laboratory report on that sample.

## Dewatering and classification equipment

After wet magnetic separation, the slurry often needs screening, dewatering, or both.

- **Round-plate filter press PT-FP-1500R** dewaters treated slurry into a filter cake. Warranty terms are confirmed in the quotation. [Product page](https://www.dellamagnet.com/products/processing/round-plate-filter-press-pt-fp-1500r/).
- **Mining vibrating screens** cover linear vibrating screens, circular vibrating screens, high-frequency vibrating screens, and dewatering screens. Vibrating screens carry a 1-year warranty. High-frequency screen parameters are provided on quotation. [Mining screens](https://www.dellamagnet.com/products/mining-screens/).

## Laboratory tests

- Magnetic separation test: Send 5–10 kg of your sample for a free wet or dry lab test; report within 5 days after sample receipt.
- Kaolin supply sample: 3 kg trial sample available; customer evaluates the results independently.

Results vary by ore and are confirmed by the sample test.

## Slurry concentration and density

Wet magnetic separation feed is often described by solids concentration by weight, Cw (%), and by slurry density. The converter in [`tools/slurry_density_calculator.py`](tools/slurry_density_calculator.py) uses the standard two-component relation, with water density taken as 1:

```text
rho_slurry = 100 / (Cw / SG_solid + (100 - Cw))
```

The default solid specific gravity is SG = 2.65, a common value for quartz and for many kaolin feeds. Bauxite is often in the range 3.0–3.2; pass that value with `--sg`. The output is a calculation from the stated SG. It is not a measured plant density, and it does not replace a density reading on the actual slurry.

```bash
python3 tools/slurry_density_calculator.py --cw 18 --sg 2.65
python3 tools/slurry_density_calculator.py --density 1.126 --sg 2.65
python3 tools/slurry_density_calculator.py --table
python3 tools/slurry_density_calculator.py --table --sg 3.1
```

## Related technical pages

- Bauxite beneficiation and calcination, including the five-step wet pilot-test videos: [https://www.magnetechina.com/equipment/bauxite-beneficiation-calcination/](https://www.magnetechina.com/equipment/bauxite-beneficiation-calcination/)
- Wet slurry magnetic separators: [https://www.powtechina.com/products/wet-slurry-magnetic-separators/](https://www.powtechina.com/products/wet-slurry-magnetic-separators/)
- Kaolin and feldspar iron removal: [https://ptmsmagnet.com/buyer-guides/kaolin-feldspar-iron-removal/](https://ptmsmagnet.com/buyer-guides/kaolin-feldspar-iron-removal/)
- Industrial kaolin: [https://www.ptmskaolin.com/](https://www.ptmskaolin.com/)

## Contact

- Email: [sales@powtechina.com](mailto:sales@powtechina.com)
- WhatsApp: +86 139 2990 7491

## License

[MIT](LICENSE)
