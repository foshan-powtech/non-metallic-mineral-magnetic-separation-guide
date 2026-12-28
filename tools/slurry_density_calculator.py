#!/usr/bin/env python3
"""Convert slurry solids concentration by weight and slurry density.

For a slurry of mineral solids and water, with water density taken as 1:

    rho_slurry = 100 / (Cw / SG_solid + (100 - Cw))

Cw is the solids concentration by weight, in percent.
SG_solid is the specific gravity of the dry solids.
rho_slurry is the slurry density relative to water (g/cm3 when water is 1 g/cm3).

The default SG is 2.65, a common value for quartz and for many kaolin feeds.
Bauxite is often about 3.0 to 3.2; set that with --sg.

The result is calculated from the SG you enter. It is not a measured density
of a plant slurry.
"""

from __future__ import annotations

import argparse
import sys


DEFAULT_SG = 2.65
TABLE_CONCENTRATIONS = list(range(1, 41))


def slurry_density(cw: float, sg: float) -> float:
    """Return slurry density for solids concentration Cw (weight %) and solid SG."""
    return 100.0 / (cw / sg + (100.0 - cw))


def concentration_from_density(rho: float, sg: float) -> float:
    """Return solids concentration by weight (%) for a slurry density and solid SG."""
    return 100.0 * sg * (rho - 1.0) / (rho * (sg - 1.0))


def _check_sg(sg: float) -> None:
    if sg <= 1.0:
        raise ValueError("solid specific gravity must be greater than 1")


def _check_cw(cw: float) -> None:
    if cw < 0.0 or cw > 100.0:
        raise ValueError("solids concentration Cw must be between 0 and 100 percent")


def _check_density(rho: float, sg: float) -> None:
    if rho < 1.0 or rho > sg:
        raise ValueError(
            "slurry density must be between 1 (water) and the solid specific gravity"
        )


def format_table(sg: float) -> str:
    lines = [
        f"Slurry concentration and density, solid SG = {sg:g}",
        "Calculated values. Water density is taken as 1.",
        "",
        f"{'Cw (%)':>8}  {'Density':>10}  {'Weight of 100 mL (g)':>22}",
    ]
    for cw in TABLE_CONCENTRATIONS:
        rho = slurry_density(float(cw), sg)
        lines.append(f"{cw:8d}  {rho:10.3f}  {rho * 100.0:22.1f}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Convert slurry solids concentration by weight (Cw, %) "
            "and slurry density, using a stated solid specific gravity."
        )
    )
    parser.add_argument(
        "--cw",
        type=float,
        help="solids concentration by weight, percent (0 to 100)",
    )
    parser.add_argument(
        "--density",
        type=float,
        help="slurry density relative to water; converts back to Cw",
    )
    parser.add_argument(
        "--sg",
        type=float,
        default=DEFAULT_SG,
        help="specific gravity of the dry solids (default: 2.65)",
    )
    parser.add_argument(
        "--table",
        action="store_true",
        help="print a concentration-density table for Cw from 1 to 40 percent",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        _check_sg(args.sg)
        chosen = [args.cw is not None, args.density is not None, args.table]
        if sum(bool(x) for x in chosen) != 1:
            parser.error("use exactly one of --cw, --density, or --table")

        if args.table:
            print(format_table(args.sg))
            return 0

        if args.cw is not None:
            _check_cw(args.cw)
            rho = slurry_density(args.cw, args.sg)
            print(f"Solid SG: {args.sg:g}")
            print(f"Solids concentration Cw: {args.cw:g} %")
            print(f"Slurry density: {rho:.3f}")
            print(f"Weight of 100 mL slurry: {rho * 100.0:.1f} g")
            return 0

        _check_density(args.density, args.sg)
        cw = concentration_from_density(args.density, args.sg)
        print(f"Solid SG: {args.sg:g}")
        print(f"Slurry density: {args.density:g}")
        print(f"Solids concentration Cw: {cw:.2f} %")
        return 0
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
