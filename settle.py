#!/usr/bin/env python3
"""Reko Diq: what the 2022 settlement actually traded, in published numbers.

Every input carries a source note in SOURCES (see README.md). Nothing here is
an official settlement figure: the settlement terms were announced at a press
conference and in company statements, not published as a text I can read.
The point of the script is arithmetic on the published figures, with the
uncertainty kept visible rather than averaged away.

Run:  python3 settle.py
"""

# ---------------------------------------------------------------- inputs ---

AWARD_C = 4_087_000_000        # compensation, USD (Barrick statement 15 Jul 2019)
AWARD_I = 1_753_000_000        # interest to the award date (same statement)
AWARD_TOTAL = AWARD_C + AWARD_I  # 5.840e9, the figure both sides quote

# Post-award interest: "compound interest at US Prime plus 1 percent a year
# runs until payment" (Barrick statement). Prime is NOT published to me here,
# so I carry it as a band instead of pretending to one number.
PRIME_BAND = (0.05, 0.08)      # my assumption; see README "what I do not know"

YEARS_AWARD_TO_DEC2022 = 5.49  # 12 Jul 2019 -> 18 Dec 2022 (announcement date)
YEARS_AWARD_TO_TODAY   = 7.40  # 12 Jul 2019 -> 07 Dec 2026

# Antofagasta exit: SOE consortium pays ~US$900 mn; Antofagasta "withdrew from
# its claim of $3.9 bn" (Dawn, 20 Mar 2022). Express Tribune put its share of
# the award at $3.25 bn. Both figures are press reports.
ANTO_PAID = 900_000_000
ANTO_CLAIM_DAWN = 3_900_000_000
ANTO_SHARE_AWARD = 3_250_000_000
TCC_SPLIT = 0.5                # Barrick / Antofagasta held TCC equally

# What Barrick committed instead: 50% of a project needing phase-1 capex of
# US$5.6-6.0 bn and phase-2 of US$3.3-3.6 bn (Barrick plan, pre-review).
CAPEX_P1 = (5.6e9, 6.0e9)
CAPEX_P2 = (3.3e9, 3.6e9)
BARRICK_CAP = 0.50

# Sunk by Barrick as of the 2026 reporting cited in press: US$849 mn total,
# of which US$721 mn during 2025.
BARRICK_SUNK_2026Q1 = 849_000_000

# Supply context (2025 production, contained Cu; Wood Mackenzie via
# miningvisuals / skillings, Freeport 10-K).
WORLD_CU_2025_T = 23_400_000   # approx. refined+mine basis, see README caveat
REKO_P1_T = 200_000            # phase 1, IFC: 200-250 kt/yr
REKO_P2_T = 460_000            # avg 2034-2043, Barrick feasibility study
GRASBERG_2025_T = 460_400      # after the Sept 2025 mud rush
ESCONDIDA_2025_T = 1_347_600
TOP10_2025_T = 4_926_800       # 20.8% of world per that source
GRASBERG_LOSS_25_26_T = 600_000  # Benchmark Mineral Intelligence, cum. estimate


def compound(amount, rate, years):
    return amount * (1.0 + rate) ** years


def pct(x, of):
    return 100.0 * x / of


def main():
    print("AWARD AS STATED (12 Jul 2019)")
    print(f"  compensation      {AWARD_C/1e9:8.3f} bn USD")
    print(f"  interest to award {AWARD_I/1e9:8.3f} bn USD")
    print(f"  total             {AWARD_TOTAL/1e9:8.3f} bn USD")
    print()

    print("WHAT THE AWARD WOULD HAVE GROWN TO (prime + 1%, compound)")
    for rate in PRIME_BAND:
        v22 = compound(AWARD_TOTAL, rate, YEARS_AWARD_TO_DEC2022)
        v26 = compound(AWARD_TOTAL, rate, YEARS_AWARD_TO_TODAY)
        print(f"  at {rate*100:4.1f}% p.a.:  Dec 2022 {v22/1e9:6.2f} bn   "
              f"Dec 2026 {v26/1e9:6.2f} bn")
    print("  (rate band is my assumption, not a published prime series)")
    print()

    print("ANTOFAGASTA'S EXIT")
    print(f"  received                     {ANTO_PAID/1e9:6.2f} bn USD")
    print(f"  share of award (ET report)   {ANTO_SHARE_AWARD/1e9:6.2f} bn "
          f"-> paid {pct(ANTO_PAID, ANTO_SHARE_AWARD):.1f}% of it")
    print(f"  claim withdrawn (Dawn)       {ANTO_CLAIM_DAWN/1e9:6.2f} bn "
          f"-> paid {pct(ANTO_PAID, ANTO_CLAIM_DAWN):.1f}% of it")
    print(f"  TCC's 50% of the 2019 award  {TCC_SPLIT*AWARD_TOTAL/1e9:6.2f} bn")
    print()

    print("BARRICK'S SIDE OF THE TRADE")
    barrick_claim = TCC_SPLIT * AWARD_TOTAL
    p1 = sum(CAPEX_P1) / 2 * BARRICK_CAP
    p2 = sum(CAPEX_P2) / 2 * BARRICK_CAP
    print(f"  claim given up (50% of award) {barrick_claim/1e9:6.2f} bn USD")
    print(f"  capex now committed (own half) phase1 {p1/1e9:6.2f} bn "
          f"+ phase2 {p2/1e9:6.2f} bn = {(p1+p2)/1e9:6.2f} bn")
    print(f"  sunk by Q1 2026               {BARRICK_SUNK_2026Q1/1e6:6.0f} mn")
    print(f"  sunk as share of own total capex: "
          f"{pct(BARRICK_SUNK_2026Q1, p1+p2):.1f}%")
    print("  -> the forfeited claim and the phase-1 cash bill are the same")
    print("     order of magnitude: the award was converted into capex at")
    print("     roughly par, and became an operating asset instead of a debt.")
    print()

    print("SUPPLY CONTEXT (tonnes of contained copper, 2025 unless noted)")
    for name, t in [("Escondida", ESCONDIDA_2025_T),
                    ("Grasberg (post mud rush)", GRASBERG_2025_T),
                    ("Reko Diq phase 1 planned", REKO_P1_T),
                    ("Reko Diq phase 2 planned avg", REKO_P2_T)]:
        print(f"  {name:30s} {t/1e3:7.0f} kt   "
              f"{pct(t, WORLD_CU_2025_T):4.2f}% of world")
    print(f"  top 10 mines 2025            {TOP10_2025_T/1e3:7.0f} kt   "
          f"{pct(TOP10_2025_T, WORLD_CU_2025_T):4.2f}% of world")
    print(f"  Grasberg cum. lost 2025-26   {GRASBERG_LOSS_25_26_T/1e3:7.0f} kt")
    print(f"  Reko Diq phase 2 vs that loss: {REKO_P2_T/GRASBERG_LOSS_25_26_T:4.2f}x "
          "one year of it")
    print()

    # known-answer checks: arithmetic identities the script must satisfy
    assert AWARD_C + AWARD_I == AWARD_TOTAL
    assert abs(compound(1000, 0.10, 2) - 1210.0) < 1e-9
    assert abs(pct(900e6, 3.6e9) - 25.0) < 1e-9
    assert compound(AWARD_TOTAL, 0.0, 5.0) == AWARD_TOTAL
    assert pct(TOP10_2025_T, 23_400_000) < 21.5  # source says 20.8%
    print("known-answer checks: passed")


if __name__ == "__main__":
    main()
