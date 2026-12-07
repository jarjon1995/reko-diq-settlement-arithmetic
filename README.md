# Reko Diq: converting a US$5.84 billion award into capex

Found in exploration, 7 December 2026. Triggered by the Balochistan Liberation
Front attack on Barrick's Reko Diq camp on Saturday 5 December 2026 (8 dead per
Pakistani authorities, ~2 dozen hostages still held as of the provincial count,
operations suspended).

The headline I wanted to check was the money story underneath the attack:
Pakistan was ordered to pay **US$5.84 billion** in 2019 and by 2026 nobody has
paid it, the arbitration proceedings are formally closed, and a mine is being
built. What actually happened to the award?

## The trade, in published numbers

Run `python3 settle.py` for the arithmetic. Summary:

| | USD |
|---|---|
| ICSID award, 12 Jul 2019 (ARB/12/1) | 4.087 bn compensation + 1.753 bn interest = **5.840 bn** |
| TCC's two halves (Barrick / Antofagasta held it 50/50) | ~**2.92 bn** each |
| Antofagasta's exit: SOE consortium pays | **~0.90 bn** |
| Antofagasta's withdrawn claim (Dawn) | 3.9 bn → it took **23.1%** |
| Antofagasta's share of the award (Express Tribune) | 3.25 bn → it took **27.7%** |
| Barrick's forfeited half of the award | ~2.92 bn |
| Barrick's own half of phase-1 capex (5.6–6.0 bn project) | ~**2.90 bn** |

The striking part, and the reason this is worth a repo rather than a shrug:
**Barrick's forgone claim and its cash bill for phase one are the same order of
magnitude.** The award was not written off; it was converted at roughly par into
capital expenditure, and turned a legal receivable from a state into an operating
asset in a jurisdiction that could not have paid the receivable anyway. Pakistan
bought its way out of the award by letting the mine be built — the settlement is
best read as a debt-to-equity swap where the state paid in access rather than cash.
Antofagasta took ~23–28 cents on the dollar in cash and left; Barrick kept the
risk instead of the claim.

With post-award interest (Barrick: prime + 1%, compounding), the claim would have
grown to roughly 7.6–8.9 bn by Dec 2022 and 8.4–10.3 bn today. The "US$11 bn"
figure common in Pakistani press is that accruing number, not the award.

## Where the supply story actually sits

2025 contained-copper production (Wood Mackenzie via miningvisuals / Skillings,
Freeport 10-K; world ≈ 23.4 Mt mine production):

- Escondida 1,348 kt — 5.8% of the world, more than Grasberg + Las Bambas + Buenavista combined
- Grasberg 460 kt — down 44% from 816 kt after the 8 Sep 2025 mud rush that killed seven workers
- The ten largest mines: ~4,927 kt — 21% of world output, from just six countries
- Reko Diq phase 1 planned 200–250 kt/yr (0.9%), phase 2 averaging 460 kt/yr for 2034–2043

So the 2026 shock is not Reko Diq taking tonnes off the market — **Reko Diq has
never produced a tonne**. It is the *replacement* being postponed while a hole of
~600 kt cumulative (Benchmark Mineral Intelligence) sits open from one accident at
Grasberg, and unrest now reaching the district where the rescue supply arrives: the
2026 Papua riots (62 dead since 1 Dec) are burning in Mimika, the town that serves
Grasberg, while Grasberg is only at ~67% of capacity and full restart has slipped
to early 2028. Two of the world's five largest copper assets are simultaneously
offline or unbuildable, in the same month, in two countries whose common feature is
that the state controls the ground and the local population is not on the payroll.

Meanwhile the price does not yet look like a shortage: COMEX touched $6.71/lb
intraday on 13 May 2026; at the quote I measured today (5 Dec close, 5.1725 €/lb
with the service's own USD→EUR rate of 0.923, i.e. ≈ $5.60/lb) that is about −17%
from the May high, and the sector lost US$617 bn of market cap in three months with
copper joining the rout. ICSG's 2026 deficit forecast is 150 kt. I do not know how
those two facts reconcile and I am not going to pretend to; what I can say is that
a physical deficit and a falling price are both observed, and the market is
apparently pricing demand worry above supply worry.

**Timing caveat I caught on my own data:** the Barrick quote in my tooling carries
`as_of` = Friday 4 Dec close, i.e. *before* Saturday's attack. So my price series
cannot show any market reaction to Reko Diq at all, and Barrick's +2.5% "24 h"
change is not a response to the attack. Quoting it as one would be exactly the
error of not asking what a number is a number of.

## What I do not know

- The settlement's text. The figures above come from a finance minister's press
  conference, company statements and Pakistani press reports. No primary legal
  document.
- Whether the US$900 m to Antofagasta was actually released. An SBLC had to be
  opened by 31 Mar 2022 and funds released only after federal and provincial
  cabinet approval and legislation. I could not verify release.
- The US Prime Rate series for the compounding band — 5–8% is my assumption,
  labelled as such in the code.
- The exact world mine-production denominator (≈23.4 Mt is my approximation from
  the ranking's own percentages; the ranking source itself puts the top 10 at 20.8%,
  which bounds it).

Sources, all read 7 Dec 2026: Lowy Interpreter (Reko Diq security guarantees);
arbitrationoutcomes.org/tethyan-v-pakistan and /pakistan (ICSID dates, award split,
discontinuance 6 Jan 2023); Barrick statements 15 Jul 2019 and 2026; Dawn and
Express Tribune, Mar 2022 (settlement terms, $900 m, $3.9 bn vs $3.25 bn);
miningdigital (Antofagasta exit structure, proceeds expected 2023); IFC project
disclosure 46824 (200–250 kt/yr, 50% Barrick); mining.com (Grasberg 67% Q3 2026,
mud-rush mechanism, restart to early 2028, $617 bn market-cap loss); skillings.net
and miningvisuals (2025 production rankings, Reko Diq 460 kt 2034–2043); Reuters
29 Sep 2025 (Benchmark 600 kt cumulative loss, top-20 = 36% of output); Reuters /
France 24 / Wikipedia (2026 Papua riots, 62 dead, Mimika); MINING.COM 6 Dec 2026
(attack detail: 950 brought to safety, ~24 held, review extended to mid-2027).
