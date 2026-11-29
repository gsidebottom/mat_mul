# mat_mul

Matrix multiplication schemes found by Greg Sidebottom in 2026: records for the number of multiplications (the rank)
or for the number of additions, and a few near records.  Every scheme in `schemes/` is in the format of
[PLinOpt](https://github.com/jgdumas/plinopt), with a straight-line program for each of its three linear maps, and has
been checked exactly.  Three of them come with Lean 4 proofs that they compute the matrix product.  The rank records
for formats with a dimension above 16 are in `large/` (deletions from LITA's squares) and `products/` (shared-factor
products and deletions from them), and the records of 2026-11-29 in `oblique/` and `constructions/`, as compressed JSON
with an exact certificate each; the largest of these and every construction are rebuilt on demand by the `rebuild.sh`
in their folder instead of being stored.

Status as of 2026-11-21, with [an update of 2026-11-28](#update-of-2026-11-28) and [one of 2026-11-29](#update-of-2026-11-29-462-rank-records) below.  "Previous best" is what we knew of when the scheme was found; the rank comparisons use
Alexandre Sedoglavic's table at [fmm.univ-lille.fr](https://fmm.univ-lille.fr/) (its `fmm_sota.json` of 2026-11-09)
and Andrew Perminov's catalog
[FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication) (commit 6f8ef61 of 2026-11-09
for the schemes of 2026-11-10 and 11; commit f70078c of 2026-11-16, still its head on 2026-11-20, for those of
2026-11-20).  On 2026-11-15 the table, now published at
[sedoglavic/fmm_digest](https://github.com/sedoglavic/fmm_digest), took up our five schemes of 2026-11-10 and 11
(it lists 1565 for ⟨13×14×14⟩, where our scheme has 1564, and 1763, 1715, 1842 and 2202 for the others) and Arhan
Canli's 708 for ⟨9×11×11⟩.  Every rank record below is still below that table, and the schemes of `large/` and
`products/` are compared with it (commit 8e6ad05).

<!-- update-2026-11-28:begin -->
### Update of 2026-11-28

**Removed: 722 schemes that were not records when we found them.**  The schemes of `products/` and `large/` were found on 2026-11-20 and 21 and compared with Sedoglavic's table only.  Two other sources, public at the time, already had the same rank or a lower one (for the format itself or for a larger format containing it) for 722 of them (530 with the same rank, 192 with a lower one), so they are no longer here: 679 of the 683 products, 42 of the 227 deletions from products and one scheme of `large/`, ⟨15×15×17:2286⟩.

- A list of serendipitous-product ranks for formats up to 32 credited to Andrew Perminov (971 formats, each with its base scheme from his catalog and its block sizes), which [solven-eu/matmulcatalog](https://github.com/solven-eu/matmulcatalog) holds as `references/perminov-serendipitous-17-32.json` and had used by 2026-09-30.  It has 601 of the removed products and 4 of the removed deletions, mostly with the very constructions we had built.  We have not found the list in Perminov's repository; his paper [arXiv:2606.02480](https://arxiv.org/abs/2606.02480) gives ranks up to 16 only.
- matmulcatalog's own catalog (`docs/catalog.json` at commit a849314 of 2026-11-16, unchanged until 2026-11-24), which derives schemes by its own constructions: 78 products, 38 deletions and the scheme of `large/`.  Its commutative schemes (Waksman's, for instance) do not count for rank and were left out of the comparison.

The removed schemes are still in the history of this repository (commit d6cdc88 for `products/`, 800b491 for `large/`).  The rest of `products/` and `large/` was checked against both sources and against the table, and stays: 4 products, 185 deletions and 106 schemes of `large/`.  The lines of the removed schemes were taken out of the check logs; the logs are otherwise those of the original runs.

**Beaten since.**  Of the 311 rank records now in this repository (16 in `schemes/`, 106 in `large/`, 189 in `products/`; our lowest rank for each format), 46 have been beaten since we found them, by 1 to 90 multiplications (954 in all), and 265 still stand.  The tables below keep the ranks and the table values as they were when each scheme was found.

- 41 by Haotian He, [heht24-cyber/fmm-oblique-records](https://github.com/heht24-cyber/fmm-oblique-records) (2026-11-24): deletions from LITA's squares along general directions instead of single indices, then 2-reduction.  5 of them are in `schemes/`, 36 in `large/`.  Sedoglavic's table took up his ten formats up to 16 the same day, as it had taken up ours on 2026-11-11 and 2026-11-23.
- 5 by schemes that matmulcatalog derived after 2026-11-16 (⟨4×14×22⟩ 827 → 826, ⟨4×14×23⟩ 866 → 862, ⟨8×16×23⟩ 1821 → 1820, ⟨8×22×31⟩ 3264 → 3255, ⟨21×26×26⟩ 7757 → 7740).

Compared on 2026-11-28 with Sedoglavic's table at fmm_digest 6d68730 (2026-11-24), He's 58 records, matmulcatalog's catalog at 0966ca5 (2026-11-26) and Perminov's list, each also through the formats that contain a given one.  Only rank records were compared; the operation counts of the schemes in "Fewest operations" were not.

| Scheme | Our rank | Now | By |
|---|---|---|---|
| [9x11x11_705_dyadic](schemes/9x11x11_705_dyadic) | 705 | 702 | He |
| [9x11x15_953_rational](schemes/9x11x15_953_rational) | 953 | 949 | He |
| [13x14x15_1645_rational](schemes/13x14x15_1645_rational) | 1645 | 1644 | He |
| [14x14x15_1715_rational](schemes/14x14x15_1715_rational) | 1715 | 1709 | He |
| [14x15x15_1842_rational](schemes/14x15x15_1842_rational) | 1842 | 1836 | He |
| [4x14x22_827_rational](products/4x14x22_827_rational) | 827 | 826 | matmulcatalog |
| [4x14x23_866_dyadic](products/4x14x23_866_dyadic) | 866 | 862 | matmulcatalog |
| [8x16x23_1821_rational](products/8x16x23_1821_rational) | 1821 | 1820 | matmulcatalog |
| [8x22x31_3264_rational](products/8x22x31_3264_rational) | 3264 | 3255 | matmulcatalog |
| [14x16x17_2278_rational](large/14x16x17_2278_rational) | 2278 | 2246 | He |
| [14x17x17_2435_rational](large/14x17x17_2435_rational) | 2435 | 2400 | He |
| [15x16x16_2193_rational](large/15x16x16_2193_rational) | 2193 | 2173 | He |
| [15x16x17_2334_rational](large/15x16x17_2334_rational) | 2334 | 2310 | He |
| [15x17x17_2490_rational](large/15x17x17_2490_rational) | 2490 | 2463 | He |
| [16x16x17_2392_rational](large/16x16x17_2392_rational) | 2392 | 2385 | He |
| [16x17x17_2553_rational](large/16x17x17_2553_rational) | 2553 | 2546 | He |
| [16x17x18_2864_rational](large/16x17x18_2864_rational) | 2864 | 2830 | He |
| [16x19x19_3293_rational](large/16x19x19_3293_rational) | 3293 | 3256 | He |
| [17x17x18_2923_rational](large/17x17x18_2923_rational) | 2923 | 2905 | He |
| [17x18x18_2982_rational](large/17x18x18_2982_rational) | 2982 | 2963 | He |
| [17x18x19_3160_rational](large/17x18x19_3160_rational) | 3160 | 3133 | He |
| [17x19x19_3354_rational](large/17x19x19_3354_rational) | 3354 | 3323 | He |
| [17x20x20_3796_rational](large/17x20x20_3796_rational) | 3796 | 3779 | He |
| [18x18x19_3225_rational](large/18x18x19_3225_rational) | 3225 | 3217 | He |
| [18x19x19_3424_rational](large/18x19x19_3424_rational) | 3424 | 3416 | He |
| [18x19x20_3784_rational](large/18x19x20_3784_rational) | 3784 | 3772 | He |
| [18x20x20_3865_rational](large/18x20x20_3865_rational) | 3865 | 3838 | He |
| [18x21x21_4327_rational](large/18x21x21_4327_rational) | 4327 | 4274 | He |
| [19x19x20_3868_rational](large/19x19x20_3868_rational) | 3868 | 3854 | He |
| [19x20x20_3935_rational](large/19x20x20_3935_rational) | 3935 | 3918 | He |
| [19x20x21_4154_rational](large/19x20x21_4154_rational) | 4154 | 4141 | He |
| [19x21x21_4394_rational](large/19x21x21_4394_rational) | 4394 | 4378 | He |
| [19x21x22_4914_rational](large/19x21x22_4914_rational) | 4914 | 4897 (via ⟨20×21×22⟩) | He |
| [19x22x22_4994_rational](large/19x22x22_4994_rational) | 4994 | 4905 | He |
| [20x20x21_4230_rational](large/20x20x21_4230_rational) | 4230 | 4221 | He |
| [20x21x21_4471_rational](large/20x21x21_4471_rational) | 4471 | 4462 | He |
| [20x21x22_4987_rational](large/20x21x22_4987_rational) | 4987 | 4897 | He |
| [20x22x22_5005_rational](large/20x22x22_5005_rational) | 5005 | 4970 | He |
| [20x23x23_5554_rational](large/20x23x23_5554_rational) | 5554 | 5495 | He |
| [21x21x22_5009_rational](large/21x21x22_5009_rational) | 5009 | 4991 | He |
| [21x22x22_5082_rational](large/21x22x22_5082_rational) | 5082 | 5060 | He |
| [21x22x23_5344_rational](large/21x22x23_5344_rational) | 5344 | 5333 | He |
| [21x23x23_5628_rational](large/21x23x23_5628_rational) | 5628 | 5608 | He |
| [21x26x26_7757_rational](large/21x26x26_7757_rational) | 7757 | 7740 | matmulcatalog |
| [22x22x23_5423_rational](large/22x22x23_5423_rational) | 5423 | 5413 | He |
| [22x23x23_5710_rational](large/22x23x23_5710_rational) | 5710 | 5700 | He |
<!-- update-2026-11-28:end -->

<!-- update-2026-11-29:begin -->
### Update of 2026-11-29: 462 rank records

**New: 462 rank records for formats with a dimension above 16 (and a few smaller ones), 16,287 products below the best ranks known to us in all.**  Each is certified by an exact check of every Brent equation (`certificate.log` in its folder).

- [`oblique/`](oblique/INDEX.md): 180 schemes (7,281 products below) found with oblique deletions, the move of Haotian He ([heht24-cyber/fmm-oblique-records](https://github.com/heht24-cyber/fmm-oblique-records)): an index is deleted along a general direction instead of a coordinate, then LITA's 2-reduction follows.  We added the move to our search and ran it on LITA's squares (79 records), on one square of Perminov's catalog (1) and on Kronecker products of small schemes from the catalog and PLinOpt (100).
- [`constructions/`](constructions/INDEX.md): 282 schemes (9,006 products below) built from certified schemes by direct sums, sub-formats and orientations; 145 of them use a scheme of Alexandre Sedoglavic's table and 16 one of He's, together with ours.

"Previous" is the lowest rank, as read on 2026-11-29, in Sedoglavic's table ([fmm_digest](https://github.com/sedoglavic/fmm_digest) 2d4e897), matmulcatalog's catalog and the repositories it tracks (b6f31a8), He's records (8822c8e), Perminov's list for formats 17 to 32 and the earlier schemes of this repository, and also every rank those imply by splits ⟨m₁+m₂×k×n⟩, Kronecker products and sub-formats, applied until nothing changes.  A rank that only such a construction reaches counts as known, so every record here is below it.  Faster schemes may exist that none of these sources lists.

168 scheme files of `oblique/` are stored (232 MB, at most 10 MB each).  The other 294 schemes, every one of `constructions/` and 12 large ones of `oblique/`, are not stored but rebuilt on demand: each such folder has a `rebuild.sh`, which runs `tools/rebuild.py`.  It fetches the inputs the folder needs into `cache/` (files of Perminov's catalog and LITA's squares at fixed commits, the schemes of Sedoglavic and He named in `external.json`, converted by `tools/mpl2json.py` and `tools/he2json.py`), rebuilds a leaf from `oblique/` first when its file is not stored, runs `kronexact build` (or `replay`), certifies the result exactly and checks that its factors are byte for byte those of the scheme certified on 2026-11-29 (SHA-256 in each `index.json`).  A construction takes seconds to build and up to a few minutes to certify; a replay from one of LITA's largest squares takes tens of minutes.  `tools/rebuild.py --all constructions` rebuilds them all.  The Sedoglavic and He schemes state no licence, so they are fetched from their sources rather than stored here.

Largest gains:

| Scheme | Rank | Previous | Gain | How |
|---|---|---|---|---|
| [28x32x32_13722_rational](oblique/28x32x32_13722_rational) | 13722 | 13994 | 272 | oblique deletions from LITA ⟨32×32×32:14196⟩ |
| [26x30x30_11443_rational](oblique/26x30x30_11443_rational) | 11443 | 11699 | 256 | oblique deletions from LITA ⟨30×30×30:11889⟩ |
| [27x31x31_12508_rational](oblique/27x31x31_12508_rational) | 12508 | 12710 | 202 | oblique deletions from LITA ⟨31×31×31:13433⟩ |
| [25x29x29_10367_rational](oblique/25x29x29_10367_rational) | 10367 | 10555 | 188 | oblique deletions from LITA ⟨29×29×29:11203⟩ |
| [26x31x31_12505_rational](constructions/26x31x31_12505_rational) | 12505 | 12692 | 187 | construction from 27×31×31:12508 ours |
| [24x28x28_9429_rational](oblique/24x28x28_9429_rational) | 9429 | 9611 | 182 | oblique deletions from LITA ⟨28×28×28:9846⟩ |
| [23x27x27_8484_rational](oblique/23x27x27_8484_rational) | 8484 | 8655 | 171 | oblique deletions from LITA ⟨27×27×27:9233⟩ |
| [22x26x26_7662_rational](oblique/22x26x26_7662_rational) | 7662 | 7819 | 157 | oblique deletions from LITA ⟨26×26×26:8051⟩ |
| [27x32x32_13722_rational](constructions/27x32x32_13722_rational) | 13722 | 13878 | 156 | construction from 28×32×32:13722 ours |
| [29x32x32_13845_rational](oblique/29x32x32_13845_rational) | 13845 | 13994 | 149 | oblique deletions from LITA ⟨32×32×32:14196⟩ |
| [27x30x31_12141_rational](constructions/27x30x31_12141_rational) | 12141 | 12289 | 148 | construction from 28×30×31:12142 ours |
| [28x30x31_12142_rational](oblique/28x30x31_12142_rational) | 12142 | 12289 | 147 | oblique deletions from LITA ⟨31×31×31:13433⟩ |

78 earlier folders of this repository now have a lower rank in the new folders (same format): [6x20x29_2116_dyadic](products/6x20x29_2116_dyadic) → [2102](oblique/6x20x29_2102_dyadic), [6x29x32_3334_dyadic](products/6x29x32_3334_dyadic) → [3318](oblique/6x29x32_3318_rational), [8x21x23_2342_integer](products/8x21x23_2342_integer) → [2335](oblique/8x21x23_2335_dyadic), [9x16x23_1981_dyadic](products/9x16x23_1981_dyadic) → [1972](oblique/9x16x23_1972_rational), [9x20x29_3042_rational](products/9x20x29_3042_rational) → [3041](oblique/9x20x29_3041_rational), [9x23x32_3863_dyadic](products/9x23x32_3863_dyadic) → [3841](constructions/9x23x32_3841_dyadic), [13x14x15_1645_rational](schemes/13x14x15_1645_rational) → [1643](oblique/13x14x15_1643_rational), [15x19x19_3229_rational](large/15x19x19_3229_rational) → [3175](oblique/15x19x19_3175_rational), [16x18x19_3102_rational](large/16x18x19_3102_rational) → [3068](oblique/16x18x19_3068_rational), [17x17x18_2923_rational](large/17x17x18_2923_rational) → [2887](oblique/17x17x18_2887_rational), [17x17x19_3106_rational](large/17x17x19_3106_rational) → [3064](oblique/17x17x19_3064_rational), [17x20x20_3796_rational](large/17x20x20_3796_rational) → [3771](oblique/17x20x20_3771_rational), [17x20x21_3997_rational](large/17x20x21_3997_rational) → [3973](oblique/17x20x21_3973_rational), [17x21x21_4258_rational](large/17x21x21_4258_rational) → [4197](oblique/17x21x21_4197_rational), [18x20x21_4073_rational](large/18x20x21_4073_rational) → [4056](oblique/18x20x21_4056_rational), [19x19x20_3868_rational](large/19x19x20_3868_rational) → [3833](oblique/19x19x20_3833_rational), [19x19x21_4092_rational](large/19x19x21_4092_rational) → [4051](oblique/19x19x21_4051_rational), [19x20x21_4154_rational](large/19x20x21_4154_rational) → [4128](oblique/19x20x21_4128_rational), [19x21x21_4394_rational](large/19x21x21_4394_rational) → [4370](oblique/19x21x21_4370_rational), [19x21x22_4914_rational](large/19x21x22_4914_rational) → [4737](constructions/19x21x22_4737_rational), [19x22x22_4994_rational](large/19x22x22_4994_rational) → [4894](oblique/19x22x22_4894_rational), [19x22x23_5173_rational](large/19x22x23_5173_rational) → [5141](oblique/19x22x23_5141_rational), [19x23x23_5480_rational](large/19x23x23_5480_rational) → [5409](oblique/19x23x23_5409_rational), [20x22x23_5255_rational](large/20x22x23_5255_rational) → [5235](oblique/20x22x23_5235_rational), [21x21x23_5277_rational](large/21x21x23_5277_rational) → [5231](oblique/21x21x23_5231_rational), [21x22x22_5082_rational](large/21x22x22_5082_rational) → [5057](oblique/21x22x22_5057_rational), [21x22x23_5344_rational](large/21x22x23_5344_rational) → [5316](oblique/21x22x23_5316_rational), [21x23x23_5628_rational](large/21x23x23_5628_rational) → [5600](oblique/21x23x23_5600_rational), [21x23x24_6224_rational](large/21x23x24_6224_rational) → [6052](constructions/21x23x24_6052_rational), [21x24x24_6331_rational](large/21x24x24_6331_rational) → [6223](oblique/21x24x24_6223_rational), [21x25x25_6911_rational](large/21x25x25_6911_rational) → [6831](oblique/21x25x25_6831_rational), [21x26x26_7757_rational](large/21x26x26_7757_rational) → [7659](constructions/21x26x26_7659_rational), [22x24x24_6352_rational](large/22x24x24_6352_rational) → [6304](oblique/22x24x24_6304_rational), [22x24x25_6650_rational](large/22x24x25_6650_rational) → [6615](oblique/22x24x25_6615_rational), [22x25x25_6997_rational](large/22x25x25_6997_rational) → [6935](oblique/22x25x25_6935_rational), [22x26x26_7819_rational](large/22x26x26_7819_rational) → [7662](oblique/22x26x26_7662_rational), [23x23x24_6344_rational](large/23x23x24_6344_rational) → [6325](oblique/23x23x24_6325_rational), [23x23x25_6662_rational](large/23x23x25_6662_rational) → [6605](oblique/23x23x25_6605_rational), [23x24x24_6424_rational](large/23x24x24_6424_rational) → [6396](oblique/23x24x24_6396_rational), [23x24x25_6734_rational](large/23x24x25_6734_rational) → [6698](oblique/23x24x25_6698_rational), [23x25x25_7078_rational](large/23x25x25_7078_rational) → [7036](oblique/23x25x25_7036_rational), [23x25x26_7757_rational](large/23x25x26_7757_rational) → [7573](constructions/23x25x26_7573_rational), [23x26x26_7876_rational](large/23x26x26_7876_rational) → [7766](oblique/23x26x26_7766_rational), [24x24x25_6820_rational](large/24x24x25_6820_rational) → [6809](oblique/24x24x25_6809_rational), [24x25x25_7157_rational](large/24x25x25_7157_rational) → [7146](oblique/24x25x25_7146_rational), [24x25x26_7870_rational](large/24x25x26_7870_rational) → [7722](constructions/24x25x26_7722_rational), [24x26x26_7943_rational](large/24x26x26_7943_rational) → [7852](oblique/24x26x26_7852_rational), [24x27x27_8655_rational](large/24x27x27_8655_rational) → [8598](oblique/24x27x27_8598_rational), [25x25x26_7943_rational](large/25x25x26_7943_rational) → [7874](oblique/25x25x26_7874_rational), [25x26x26_7997_rational](large/25x26x26_7997_rational) → [7951](oblique/25x26x26_7951_rational), [25x26x27_8345_rational](large/25x26x27_8345_rational) → [8307](oblique/25x26x27_8307_rational), [25x27x27_8743_rational](large/25x27x27_8743_rational) → [8708](oblique/25x27x27_8708_rational), [25x28x28_9658_rational](large/25x28x28_9658_rational) → [9541](oblique/25x28x28_9541_rational), [26x26x27_8437_rational](large/26x26x27_8437_rational) → [8426](oblique/26x26x27_8426_rational), [26x27x27_8828_rational](large/26x27x27_8828_rational) → [8817](oblique/26x27x27_8817_rational), [26x27x28_9652_rational](large/26x27x28_9652_rational) → [9493](constructions/26x27x28_9493_rational), [26x28x28_9730_rational](large/26x28x28_9730_rational) → [9632](oblique/26x28x28_9632_rational), [26x29x29_10555_rational](large/26x29x29_10555_rational) → [10488](oblique/26x29x29_10488_rational), [27x27x28_9730_rational](large/27x27x28_9730_rational) → [9655](oblique/27x27x28_9655_rational), [27x28x28_9788_rational](large/27x28x28_9788_rational) → [9738](oblique/27x28x28_9738_rational), [27x28x29_10191_rational](large/27x28x29_10191_rational) → [10164](oblique/27x28x29_10164_rational), [27x29x29_10648_rational](large/27x29x29_10648_rational) → [10605](oblique/27x29x29_10605_rational), [27x30x30_11699_rational](large/27x30x30_11699_rational) → [11559](oblique/27x30x30_11559_rational), [28x28x29_10290_rational](large/28x28x29_10290_rational) → [10279](oblique/28x28x29_10279_rational), [28x29x29_10739_rational](large/28x29x29_10739_rational) → [10727](oblique/28x29x29_10727_rational), [28x29x30_11682_rational](large/28x29x30_11682_rational) → [11512](constructions/28x29x30_11512_rational), [28x30x30_11765_rational](large/28x30x30_11765_rational) → [11659](oblique/28x30x30_11659_rational), [28x31x31_12710_rational](large/28x31x31_12710_rational) → [12637](oblique/28x31x31_12637_rational), [29x29x30_11765_rational](large/29x29x30_11765_rational) → [11684](oblique/29x29x30_11684_rational), [29x30x30_11827_rational](large/29x30x30_11827_rational) → [11773](oblique/29x30x30_11773_rational), [29x30x31_12289_rational](large/29x30x31_12289_rational) → [12263](oblique/29x30x31_12263_rational), [29x31x31_12809_rational](large/29x31x31_12809_rational) → [12762](oblique/29x31x31_12762_rational), [29x32x32_13994_rational](large/29x32x32_13994_rational) → [13845](oblique/29x32x32_13845_rational), [30x30x31_12395_rational](large/30x30x31_12395_rational) → [12383](oblique/30x30x31_12383_rational), [30x31x31_12906_rational](large/30x31x31_12906_rational) → [12893](oblique/30x31x31_12893_rational), [30x32x32_14064_rational](large/30x32x32_14064_rational) → [13951](oblique/30x32x32_13951_rational), [31x31x32_14064_rational](large/31x31x32_14064_rational) → [13977](oblique/31x31x32_13977_rational), [31x32x32_14130_rational](large/31x32x32_14130_rational) → [14072](oblique/31x32x32_14072_rational).  They stay, as the record each was when found; where the earlier scheme needs fewer inverses (its folder name says integer or dyadic and the new one's does not), it is still the lowest rank over that ring.

Credit: the oblique move is Haotian He's; the square schemes and the 2-reduction are LITA's (Khoruzhii, Serafin, Gelss, Pokutta); the small schemes of the products come from Andrew Perminov's catalog and PLinOpt; the constructions use schemes of Sedoglavic's and He's collections as parts.  The search, the choice of deletions and the constructions are ours.
<!-- update-2026-11-29:end -->


## Index

### Fewest operations at a given rank

| Scheme | Format | Operations | Previous best | Valid over | Exponent | Found | Lean proof |
|---|---|---|---|---|---|---|---|
| [3x3x3_23_55](schemes/3x3x3_23_55) | ⟨3×3×3:23⟩ | 55 additions: 13 + 14 + 28 | 56 (Sun, April 2026) | every ring | 2.854050 | 2026-07-05 | [Correct.lean](lean/Mm/Correct.lean), [Matrix.lean](lean/Mm/Matrix.lean) |
| [3x3x3_23_ks51](schemes/3x3x3_23_ks51) | ⟨3×3×3:23⟩ | 51 additions per recursive step: 12 + 13 + 26, in an alternative basis; the basis changes take 4 + 4 + 3 more | ties Stapleton and Perminov's 51 (September 2026, posted first); Nielsen's 52 | every ring | 2.854050 | 2026-10-11 | [Ring51.lean](lean/Mm/Ring51.lean) |
| [4x4x4_48_201](schemes/4x4x4_48_201) | ⟨4×4×4:48⟩ | 201: 197 additions and 4 halvings; 55 + 57 + 89 | 202 (Patel, October 2026); 204 published | rings in which 2 is invertible | 2.792481 | 2026-10-21 | [Correct48_201.lean](lean/Mm/Correct48_201.lean), [Ring_4x4_48_201.lean](lean/Mm/Ring_4x4_48_201.lean) |
| [4x4x4_47_mod_2_166](schemes/4x4x4_47_mod_2_166) | ⟨4×4×4:47⟩ | 166 XORs: 44 + 48 + 74, and a second point 43 + 48 + 75 | 167 (ours); 170 in PLinOpt | characteristic 2 | 2.777294 | 2026-11-08 | none |

### Lowest rank for rectangular formats

Grouped by what the coefficients need: integers, which work over every ring; ℤ[1/2], which needs only 2 to be
invertible; and rationals with other denominators.  "Previous best" is Sedoglavic's table / Perminov's catalog when
the scheme was found, and "(ours)" marks a catalog entry that is one of our earlier schemes.  None of these has a
Lean proof.

#### Integer coefficients: valid over every ring

| Scheme | Format | Rank | Previous best: table / catalog | Valid over | Exponent (previous) | Operations: additions + scalings | Found |
|---|---|---|---|---|---|---|---|
| [4x11x14_426_integer](schemes/4x11x14_426_integer) | ⟨4×11×14⟩ | 426 | 429 / 429 | every ring | 2.827747 (2.831025) | 2,655 + 10 | 2026-11-20 |
| [13x14x16_1805_ternary](schemes/13x14x16_1805_ternary) | ⟨13×14×16⟩ | 1805 | with integer coefficients: 1806 in the catalog; with rational ones: 1796 / 1796 | every ring | 2.820119 (2.818239 with rational coefficients) | 10,903 + 0 | 2026-11-10 |

The ⟨4×11×14⟩ scheme has coefficients between −2 and 2 and is below the table and the catalog outright; the catalog's
best integer scheme for the format has rank 429 as well.  The ternary 13×14×16 scheme is a record only among schemes
with integer coefficients; a rational scheme of rank 1796 is known.

#### Coefficients in ℤ[1/2]: valid wherever 2 is invertible

| Scheme | Format | Rank | Previous best: table / catalog | Valid over | Exponent (previous) | Operations: additions + scalings | Found |
|---|---|---|---|---|---|---|---|
| [4x11x13_397_dyadic](schemes/4x11x13_397_dyadic) | ⟨4×11×13⟩ | 397 | 400 / 400 | 2 invertible | 2.827440 (2.830997) | 2,602 + 72 | 2026-11-20 |
| [4x11x16_477_dyadic](schemes/4x11x16_477_dyadic) | ⟨4×11×16⟩ | 477 | 480 / 480 | 2 invertible | 2.821896 (2.824765) | 2,702 + 6 | 2026-11-20 |
| [4x13x14_498_dyadic](schemes/4x13x14_498_dyadic) | ⟨4×13×14⟩ | 498 | 500 / 500 | 2 invertible | 2.827155 (2.828979) | 7,631 + 4,261 | 2026-11-20 |
| [8x11x13_749_dyadic](schemes/8x11x13_749_dyadic) | ⟨8×11×13⟩ | 749 | 750 / 750 | 2 invertible | 2.819570 (2.820138) | 7,502 + 1,606 | 2026-11-20 |
| [9x11x11_705_dyadic](schemes/9x11x11_705_dyadic) | ⟨9×11×11⟩ | 705 | 710 / 708 | 2 invertible | 2.813464 (2.815285) | 7,347 + 2,674 | 2026-11-20 |
| [9x11x16_987_dyadic](schemes/9x11x16_987_dyadic) | ⟨9×11×16⟩ | 987 | 996 / 996 | 2 invertible | 2.807387 (2.811083) | 9,985 + 3,807 | 2026-11-20 |
| [11x13x16_1444_dyadic](schemes/11x13x16_1444_dyadic) | ⟨11×13×16⟩ | 1444 | 1446 / 1446 | 2 invertible | 2.821499 (2.822036) | 9,988 + 457 | 2026-11-20 |

Every denominator in these seven is a power of 2, at most 16, and their programs divide by powers of 2 only.

#### Rational coefficients with other denominators

| Scheme | Format | Rank | Previous best: table / catalog | Valid over | Exponent (previous) | Operations: additions + scalings | Found |
|---|---|---|---|---|---|---|---|
| [9x11x15_953_rational](schemes/9x11x15_953_rational) | ⟨9×11×15⟩ | 953 | 956 / 956 | 2 and 3 invertible | 2.817796 (2.819087) | 10,054 + 3,403 | 2026-11-20 |
| [13x13x14_1477_rational](schemes/13x13x14_1477_rational) | ⟨13×13×14⟩ | 1477 | 1511 / 1511 | 2, 5 and 17 invertible | 2.818050 (2.826838) | 14,475 + 5,231 | 2026-11-20 |
| [13x13x15_1577_rational](schemes/13x13x15_1577_rational) | ⟨13×13×15⟩ | 1577 | 1591 / 1591 | 2, 5 and 17 invertible | 2.818319 (2.821702) | 14,718 + 5,044 | 2026-11-20 |
| [13x14x14_1538_rational](schemes/13x14x14_1538_rational) | ⟨13×14×14⟩ | 1538 | 1579 / 1564 (ours) | 2, 5 and 17 invertible | 2.806902 (2.813315) | 15,078 + 5,447 | 2026-11-20 |
| [13x14x15_1645_rational](schemes/13x14x15_1645_rational) | ⟨13×14×15⟩ | 1645 | 1681 / 1681 | 2, 5 and 17 invertible | 2.807928 (2.816137) | 15,678 + 5,594 | 2026-11-20 |
| [13x15x15_1762_rational](schemes/13x15x15_1762_rational) | ⟨13×15×15⟩ | 1762 | 1776 / 1763 (ours) | 2, 5 and 17 invertible | 2.809482 (2.809695) | 16,036 + 5,424 | 2026-11-20 |
| [14x14x15_1715_rational](schemes/14x14x15_1715_rational) | ⟨14×14×15⟩ | 1715 | 1789 / 1790 | 2, 5 and 17 invertible | 2.797526 (2.813395) | 16,825 + 3,890 | 2026-11-10 |
| [14x15x15_1842_rational](schemes/14x15x15_1842_rational) | ⟨14×15×15⟩ | 1842 | 1848 / 1848 | 2, 5 and 17 invertible | 2.800171 (2.801382) | 17,598 + 3,933 | 2026-11-10 |
| [15x16x16_2200_rational](schemes/15x16x16_2200_rational) | ⟨15×16×16⟩ | 2200 | 2220 / 2223; ours 2202 | 2, 3, 5 and 7 invertible | 2.797528 (2.797859) | 43,330 + 22,473 | 2026-11-20 |

⟨15×16×16⟩ has since gone lower: [15x16x16_2193_rational](large/15x16x16_2193_rational), found 2026-11-21 from LITA's
⟨17×17×17:2723⟩ by four deletions, has rank 2193.  It is listed with the larger formats below and is in `large/` as
compressed JSON without PLinOpt programs; 15x16x16_2200 stays here as the lowest rank we have with programs.

A scheme for ⟨m×k×n⟩ gives one of the same rank for every ordering of m, k and n, by cyclic rotation and
transposition of the trilinear form, so the tables of records index formats by the sorted shape, and every scheme
here is stored in that ordering.  Four of them (13x13x14_1477, 13x13x15_1577, 13x14x15_1645 and 15x16x16_2200) were
found in another ordering and rotated or transposed with [tools/scheme_orient.py](tools/scheme_orient.py); the result
was verified exactly again ([sorted_formats.verify.log](checks/discovery/sorted_formats.verify.log)).

#### Larger formats: deletions from LITA's squares 17³ to 32³

<!-- large:begin -->
105 formats with a dimension above 16 and ⟨15×16×16⟩, each below Sedoglavic's table of 2026-11-15 (by 9 to 723 products, 21,125 in total).  Every scheme is one of LITA's square schemes ⟨k×k×k⟩ (here k = 17, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32) with one or more indices deleted, each deletion followed by LITA's 2-reduction.  The square schemes and the reduction are theirs; the choice of deletions and of the products to drop is ours.

- **Deletions.** `I5` removes row 5 of A, `J5` the inner index 5 (a column of A with the matching row of B) and `K5` column 5 of B, counted from 0 in the scheme as it stands after the earlier deletions.
- **Coefficients.** All are rational; "Invertible" lists the primes that occur in denominators.
- **What is listed.** The lowest rank we certified for each format, and only formats for which no larger format in this list has the same or a lower rank.
- **Form.** Compressed JSON in [large/](large), one folder per scheme, not PLinOpt files: see [Files](#files).  Each was certified by evaluating every Brent equation in exact integer arithmetic ([checks/check_large.log](checks/check_large.log)).
- **No file above 10 MB.** 9 schemes marked "no file" are reported here only: their compressed files are 12 to 17 MB.  Each of their folders holds the paths and the certificate log, which ends with the exact check of the scheme; `tools/kronexact replay` on the paths rebuilds and re-certifies it from LITA's file.

| Scheme | Format | Rank | Table | Gain | From LITA's | Deletions | Invertible | Exponent (table's) | Found |
|---|---|---|---|---|---|---|---|---|---|
| [14x16x17_2278_rational](large/14x16x17_2278_rational) | ⟨14×16×17⟩ | 2278 | 2306 | 28 | ⟨17×17×17:2723⟩ | `I0`, `J0`, `I15`, `I0` | 2, 3, 5, 7 | 2.813045 (2.817490) | 2026-11-21 |
| [14x17x17_2435_rational](large/14x17x17_2435_rational) | ⟨14×17×17⟩ | 2435 | 2456 | 21 | ⟨17×17×17:2723⟩ | `I0`, `I15`, `I0` | 2, 3, 5, 7 | 2.816586 (2.819687) | 2026-11-20 |
| [15x16x16_2193_rational](large/15x16x16_2193_rational) | ⟨15×16×16⟩ | 2193 | 2202 | 9 | ⟨17×17×17:2723⟩ | `I0`, `J0`, `I15`, `K0` | 2, 3, 5, 7 | 2.796370 (2.797859) | 2026-11-21 |
| [15x16x17_2334_rational](large/15x16x17_2334_rational) | ⟨15×16×17⟩ | 2334 | 2442 | 108 | ⟨17×17×17:2723⟩ | `I0`, `J0`, `I15` | 2, 3, 5, 7 | 2.798464 (2.814786) | 2026-11-20 |
| [15x17x17_2490_rational](large/15x17x17_2490_rational) | ⟨15×17×17⟩ | 2490 | 2622 | 132 | ⟨17×17×17:2723⟩ | `I0`, `I15` | 2, 3, 5, 7 | 2.801383 (2.819887) | 2026-11-20 |
| [15x19x19_3229_rational](large/15x19x19_3229_rational) | ⟨15×19×19⟩ | 3229 | 3260 | 31 | ⟨19×19×19:3633⟩ | `I0`, `I17`, `I0`, `I0` | 2, 3, 5, 7 | 2.819587 (2.822921) | 2026-11-21 |
| [16x16x17_2392_rational](large/16x16x17_2392_rational) | ⟨16×16×17⟩ | 2392 | 2492 | 100 | ⟨17×17×17:2723⟩ | `I0`, `J0` | 2, 3, 5, 7 | 2.785697 (2.800361) | 2026-11-20 |
| [16x17x17_2553_rational](large/16x17x17_2553_rational) | ⟨16×17×17⟩ | 2553 | 2706 | 153 | ⟨17×17×17:2723⟩ | `I0` | 2, 3, 5, 7 | 2.788841 (2.809532) | 2026-11-20 |
| [16x17x18_2864_rational](large/16x17x18_2864_rational) | ⟨16×17×18⟩ | 2864 | 2884 | 20 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17`, `J0`, `I0`, `K18` | 2, 3, 5, 7 | 2.810668 (2.813125) | 2026-11-21 |
| [16x17x19_3029_rational](large/16x17x19_3029_rational) | ⟨16×17×19⟩ | 3029 | 3066 | 37 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17`, `J0`, `I0` | 2, 3, 5, 7 | 2.812548 (2.816808) | 2026-11-21 |
| [16x18x19_3102_rational](large/16x18x19_3102_rational) | ⟨16×18×19⟩ | 3102 | 3204 | 102 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17`, `I16` | 2, 3, 5, 7 | 2.802171 (2.813447) | 2026-11-21 |
| [16x19x19_3293_rational](large/16x19x19_3293_rational) | ⟨16×19×19⟩ | 3293 | 3408 | 115 | ⟨19×19×19:3633⟩ | `I0`, `I17`, `I0` | 2, 3, 5, 7 | 2.805375 (2.817265) | 2026-11-20 |
| [17x17x18_2923_rational](large/17x17x18_2923_rational) | ⟨17×17×18⟩ | 2923 | 3012 | 89 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17`, `K0`, `J0` | 2, 3, 5, 7 | 2.797904 (2.808419) | 2026-11-21 |
| [17x17x19_3106_rational](large/17x17x19_3106_rational) | ⟨17×17×19⟩ | 3106 | 3165 | 59 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17`, `J0` | 2, 3, 5, 7 | 2.801492 (2.808048) | 2026-11-21 |
| [17x18x18_2982_rational](large/17x18x18_2982_rational) | ⟨17×18×18⟩ | 2982 | 3031 | 49 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17`, `K0` | 2, 3, 5, 7 | 2.786298 (2.791974) | 2026-11-21 |
| [17x18x19_3160_rational](large/17x18x19_3160_rational) | ⟨17×18×19⟩ | 3160 | 3337 | 177 | ⟨19×19×19:3633⟩ | `I0`, `J0`, `I17` | 2, 3, 5, 7 | 2.788984 (2.807847) | 2026-11-20 |
| [17x19x19_3354_rational](large/17x19x19_3354_rational) | ⟨17×19×19⟩ | 3354 | 3633 | 279 | ⟨19×19×19:3633⟩ | `I0`, `I17` | 2, 3, 5, 7 | 2.792189 (2.819673) | 2026-11-20 |
| [17x19x20_3703_rational](large/17x19x20_3703_rational) | ⟨17×19×20⟩ | 3703 | 3800 | 97 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `I0`, `K20`, `I0`, `K0` | 2, 7, 29 | 2.809713 (2.818555) | 2026-11-21 |
| [17x20x20_3796_rational](large/17x20x20_3796_rational) | ⟨17×20×20⟩ | 3796 | 3972 | 176 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `I0`, `K20`, `I0` | 2, 7, 29 | 2.801814 (2.817222) | 2026-11-21 |
| [17x20x21_3997_rational](large/17x20x21_3997_rational) | ⟨17×20×21⟩ | 3997 | 4174 | 177 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `I0`, `I17` | 2, 7, 29 | 2.803853 (2.818502) | 2026-11-21 |
| [17x21x21_4258_rational](large/17x21x21_4258_rational) | ⟨17×21×21⟩ | 4258 | 4310 | 52 | ⟨21×21×21:4723⟩ | `I0`, `I19`, `I18`, `I0` | 2, 7, 29 | 2.809789 (2.813871) | 2026-11-21 |
| [18x18x19_3225_rational](large/18x18x19_3225_rational) | ⟨18×18×19⟩ | 3225 | 3355 | 130 | ⟨19×19×19:3633⟩ | `I0`, `J0` | 2, 3, 5, 7 | 2.777714 (2.791302) | 2026-11-20 |
| [18x19x19_3424_rational](large/18x19x19_3424_rational) | ⟨18×19×19⟩ | 3424 | 3633 | 209 | ⟨19×19×19:3633⟩ | `I0` | 2, 3, 5, 7 | 2.781068 (2.801315) | 2026-11-20 |
| [18x19x20_3784_rational](large/18x19x20_3784_rational) | ⟨18×19×20⟩ | 3784 | 3878 | 94 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `I0`, `K20`, `K0` | 2, 7, 29 | 2.798878 (2.807214) | 2026-11-21 |
| [18x19x21_4012_rational](large/18x19x21_4012_rational) | ⟨18×19×21⟩ | 4012 | 4090 | 78 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `J19`, `I0` | 2, 3, 7, 29 | 2.803266 (2.809772) | 2026-11-21 |
| [18x20x20_3865_rational](large/18x20x20_3865_rational) | ⟨18×20×20⟩ | 3865 | 3994 | 129 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `I0`, `K20` | 2, 7, 29 | 2.789868 (2.800957) | 2026-11-21 |
| [18x20x21_4073_rational](large/18x20x21_4073_rational) | ⟨18×20×21⟩ | 4073 | 4257 | 184 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `I0` | 2, 7, 29 | 2.792235 (2.807077) | 2026-11-21 |
| [18x21x21_4327_rational](large/18x21x21_4327_rational) | ⟨18×21×21⟩ | 4327 | 4440 | 113 | ⟨21×21×21:4723⟩ | `I0`, `I19`, `I18` | 2, 7, 29 | 2.797274 (2.805887) | 2026-11-20 |
| [19x19x20_3868_rational](large/19x19x20_3868_rational) | ⟨19×19×20⟩ | 3868 | 3994 | 126 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `K20`, `K0` | 2, 7, 29 | 2.789259 (2.800083) | 2026-11-21 |
| [19x19x21_4092_rational](large/19x19x21_4092_rational) | ⟨19×19×21⟩ | 4092 | 4184 | 92 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `J19` | 2, 7, 29 | 2.792931 (2.800397) | 2026-11-21 |
| [19x20x20_3935_rational](large/19x20x20_3935_rational) | ⟨19×20×20⟩ | 3935 | 3994 | 59 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0`, `K20` | 2, 7, 29 | 2.779014 (2.784010) | 2026-11-21 |
| [19x20x21_4154_rational](large/19x20x21_4154_rational) | ⟨19×20×21⟩ | 4154 | 4374 | 220 | ⟨21×21×21:4723⟩ | `I0`, `J0`, `I0` | 2, 7, 29 | 2.782007 (2.799238) | 2026-11-20 |
| [19x21x21_4394_rational](large/19x21x21_4394_rational) | ⟨19×21×21⟩ | 4394 | 4723 | 329 | ⟨21×21×21:4723⟩ | `I0`, `I19` | 2, 7, 29 | 2.785635 (2.809614) | 2026-11-20 |
| [19x21x22_4914_rational](large/19x21x22_4914_rational) | ⟨19×21×22⟩ | 4914 | 4983 | 69 | ⟨22×22×22:5141⟩ | `J0`, `J0`, `J19`, `K0` | 2, 3, 11 | 2.808317 (2.812924) | 2026-11-21 |
| [19x22x22_4994_rational](large/19x22x22_4994_rational) | ⟨19×22×22⟩ | 4994 | 5141 | 147 | ⟨22×22×22:5141⟩ | `J0`, `J0`, `J19` | 2, 3, 11 | 2.799311 (2.808847) | 2026-11-20 |
| [19x22x23_5173_rational](large/19x22x23_5173_rational) | ⟨19×22×23⟩ | 5173 | 5440 | 267 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `I0`, `I0` | 2, 3, 11 | 2.797262 (2.813725) | 2026-11-21 |
| [19x23x23_5480_rational](large/19x23x23_5480_rational) | ⟨19×23×23⟩ | 5480 | 5656 | 176 | ⟨23×23×23:6009⟩ | `I0`, `I21`, `I20`, `I19` | 2, 3, 11 | 2.802538 (2.812828) | 2026-11-21 |
| [20x20x21_4230_rational](large/20x20x21_4230_rational) | ⟨20×20×21⟩ | 4230 | 4394 | 164 | ⟨21×21×21:4723⟩ | `I0`, `J0` | 2, 7, 29 | 2.772234 (2.784863) | 2026-11-20 |
| [20x21x21_4471_rational](large/20x21x21_4471_rational) | ⟨20×21×21⟩ | 4471 | 4723 | 252 | ⟨21×21×21:4723⟩ | `I0` | 2, 7, 29 | 2.775643 (2.793750) | 2026-11-20 |
| [20x21x22_4987_rational](large/20x21x22_4987_rational) | ⟨20×21×22⟩ | 4987 | 5035 | 48 | ⟨22×22×22:5141⟩ | `J0`, `K21`, `K0` | 2, 3, 11 | 2.797387 (2.800534) | 2026-11-20 |
| [20x21x23_5178_rational](large/20x21x23_5178_rational) | ⟨20×21×23⟩ | 5178 | 5330 | 152 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `J0`, `I0` | 2, 3, 11 | 2.796123 (2.805582) | 2026-11-21 |
| [20x22x22_5005_rational](large/20x22x22_5005_rational) | ⟨20×22×22⟩ | 5005 | 5141 | 136 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `I0`, `K22` | 2, 3, 11 | 2.784385 (2.793149) | 2026-11-21 |
| [20x22x23_5255_rational](large/20x22x23_5255_rational) | ⟨20×22×23⟩ | 5255 | 5581 | 326 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `I0` | 2, 3, 11 | 2.786820 (2.806399) | 2026-11-21 |
| [20x23x23_5554_rational](large/20x23x23_5554_rational) | ⟨20×23×23⟩ | 5554 | 5903 | 349 | ⟨23×23×23:6009⟩ | `I0`, `I21`, `I20` | 2, 3, 11 | 2.791367 (2.811097) | 2026-11-21 |
| [20x25x25_6828_rational](large/20x25x25_6828_rational) | ⟨20×25×25⟩ | 6828 | 6924 | 96 | ⟨25×25×25:7507⟩ | `I0`, `I0`, `I0`, `I21`, `I0` | 2, 3, 5, 37 | 2.807697 (2.812137) | 2026-11-21 |
| [21x21x22_5009_rational](large/21x21x22_5009_rational) | ⟨21×21×22⟩ | 5009 | 5141 | 132 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `K0`, `J0` | 2, 3, 11 | 2.783958 (2.792458) | 2026-11-21 |
| [21x21x23_5277_rational](large/21x21x23_5277_rational) | ⟨21×21×23⟩ | 5277 | 5395 | 118 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `J0` | 2, 3, 11 | 2.787493 (2.794685) | 2026-11-21 |
| [21x22x22_5082_rational](large/21x22x22_5082_rational) | ⟨21×22×22⟩ | 5082 | 5141 | 59 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21`, `K0` | 2, 3, 11 | 2.774626 (2.778379) | 2026-11-21 |
| [21x22x23_5344_rational](large/21x22x23_5344_rational) | ⟨21×22×23⟩ | 5344 | 5603 | 259 | ⟨23×23×23:6009⟩ | `I0`, `J0`, `I21` | 2, 3, 11 | 2.777589 (2.792903) | 2026-11-21 |
| [21x23x23_5628_rational](large/21x23x23_5628_rational) | ⟨21×23×23⟩ | 5628 | 6009 | 381 | ⟨23×23×23:6009⟩ | `I0`, `I21` | 2, 3, 11 | 2.781010 (2.802105) | 2026-11-20 |
| [21x23x24_6224_rational](large/21x23x24_6224_rational) | ⟨21×23×24⟩ | 6224 | 6339 | 115 | ⟨24×24×24:6488⟩ | `J0`, `J0`, `J0`, `K0` | 2, 3, 5, 37 | 2.800631 (2.806500) | 2026-11-21 |
| [21x24x24_6331_rational](large/21x24x24_6331_rational) | ⟨21×24×24⟩ | 6331 | 6440 | 109 | ⟨24×24×24:6488⟩ | `J0`, `J0`, `J0` | 2, 3, 5, 37 | 2.793392 (2.798839) | 2026-11-21 |
| [21x24x25_6564_rational](large/21x24x25_6564_rational) | ⟨21×24×25⟩ | 6564 | 6924 | 360 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `I0`, `I0` | 2, 3, 5, 37 | 2.792798 (2.809763) | 2026-11-21 |
| [21x25x25_6911_rational](large/21x25x25_6911_rational) | ⟨21×25×25⟩ | 6911 | 7223 | 312 | ⟨25×25×25:7507⟩ | `I0`, `I0`, `I0`, `I21` | 2, 3, 5, 37 | 2.797073 (2.811043) | 2026-11-21 |
| [21x26x26_7757_rational](large/21x26x26_7757_rational) | ⟨21×26×26⟩ | 7757 | 7781 | 24 | ⟨26×26×26:8051⟩ | `J0`, `J0`, `J0`, `J0`, `J0` | 2, 5, 11 | 2.810360 (2.811329) | 2026-11-21 |
| [22x22x23_5423_rational](large/22x22x23_5423_rational) | ⟨22×22×23⟩ | 5423 | 5625 | 202 | ⟨23×23×23:6009⟩ | `I0`, `J0` | 2, 3, 11 | 2.768446 (2.780221) | 2026-11-20 |
| [22x23x23_5710_rational](large/22x23x23_5710_rational) | ⟨22×23×23⟩ | 5710 | 6009 | 299 | ⟨23×23×23:6009⟩ | `I0` | 2, 3, 11 | 2.771826 (2.788181) | 2026-11-20 |
| [22x23x24_6321_rational](large/22x23x24_6321_rational) | ⟨22×23×24⟩ | 6321 | 6396 | 75 | ⟨24×24×24:6488⟩ | `J0`, `J0`, `K0` | 2, 3, 5, 37 | 2.791711 (2.795474) | 2026-11-21 |
| [22x23x25_6557_rational](large/22x23x25_6557_rational) | ⟨22×23×25⟩ | 6557 | 6752 | 195 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `J0`, `I0` | 2, 3, 5, 37 | 2.791288 (2.800596) | 2026-11-21 |
| [22x24x24_6352_rational](large/22x24x24_6352_rational) | ⟨22×24×24⟩ | 6352 | 6488 | 136 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `K0`, `I0` | 2, 3, 5, 37 | 2.780688 (2.787415) | 2026-11-21 |
| [22x24x25_6650_rational](large/22x24x25_6650_rational) | ⟨22×24×25⟩ | 6650 | 7016 | 366 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `I0` | 2, 3, 5, 37 | 2.783220 (2.800161) | 2026-11-21 |
| [22x25x25_6997_rational](large/22x25x25_6997_rational) | ⟨22×25×25⟩ | 6997 | 7441 | 444 | ⟨25×25×25:7507⟩ | `I0`, `I0`, `I0` | 2, 3, 5, 37 | 2.787311 (2.806681) | 2026-11-21 |
| [22x26x26_7819_rational](large/22x26x26_7819_rational) | ⟨22×26×26⟩ | 7819 | 7906 | 87 | ⟨26×26×26:8051⟩ | `J0`, `J0`, `J0`, `J0` | 2, 5, 11 | 2.799238 (2.802693) | 2026-11-21 |
| [23x23x24_6344_rational](large/23x23x24_6344_rational) | ⟨23×23×24⟩ | 6344 | 6488 | 144 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `K0`, `J0` | 2, 3, 5, 37 | 2.779731 (2.786857) | 2026-11-21 |
| [23x23x25_6662_rational](large/23x23x25_6662_rational) | ⟨23×23×25⟩ | 6662 | 6814 | 152 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `J0` | 2, 3, 5, 37 | 2.783235 (2.790367) | 2026-11-21 |
| [23x24x24_6424_rational](large/23x24x24_6424_rational) | ⟨23×24×24⟩ | 6424 | 6488 | 64 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23`, `K0` | 2, 3, 5, 37 | 2.771228 (2.774361) | 2026-11-21 |
| [23x24x25_6734_rational](large/23x24x25_6734_rational) | ⟨23×24×25⟩ | 6734 | 7040 | 306 | ⟨25×25×25:7507⟩ | `I0`, `J0`, `I23` | 2, 3, 5, 37 | 2.774192 (2.788178) | 2026-11-21 |
| [23x25x25_7078_rational](large/23x25x25_7078_rational) | ⟨23×25×25⟩ | 7078 | 7507 | 429 | ⟨25×25×25:7507⟩ | `I0`, `I0` | 2, 3, 5, 37 | 2.777975 (2.796416) | 2026-11-20 |
| [23x25x26_7757_rational](large/23x25x26_7757_rational) | ⟨23×25×26⟩ | 7757 | 7915 | 158 | ⟨26×26×26:8051⟩ | `J0`, `J0`, `J0`, `K0` | 2, 5, 11, 41 | 2.795230 (2.801523) | 2026-11-21 |
| [23x26x26_7876_rational](large/23x26x26_7876_rational) | ⟨23×26×26⟩ | 7876 | 8051 | 175 | ⟨26×26×26:8051⟩ | `J0`, `J0`, `J0` | 2, 5, 11, 41 | 2.788603 (2.795434) | 2026-11-21 |
| [24x24x25_6820_rational](large/24x24x25_6820_rational) | ⟨24×24×25⟩ | 6820 | 7064 | 244 | ⟨25×25×25:7507⟩ | `I0`, `J0` | 2, 3, 5, 37 | 2.765837 (2.776851) | 2026-11-20 |
| [24x25x25_7157_rational](large/24x25x25_7157_rational) | ⟨24×25×25⟩ | 7157 | 7507 | 350 | ⟨25×25×25:7507⟩ | `I0` | 2, 3, 5, 37 | 2.769143 (2.784039) | 2026-11-20 |
| [24x25x26_7870_rational](large/24x25x26_7870_rational) | ⟨24×25×26⟩ | 7870 | 7977 | 107 | ⟨26×26×26:8051⟩ | `J0`, `J0`, `K0` | 2, 5, 11, 41 | 2.787402 (2.791598) | 2026-11-21 |
| [24x26x26_7943_rational](large/24x26x26_7943_rational) | ⟨24×26×26⟩ | 7943 | 8051 | 108 | ⟨26×26×26:8051⟩ | `J0`, `J0` | 2, 5, 11, 41 | 2.778982 (2.783161) | 2026-11-20 |
| [24x27x27_8655_rational](large/24x27x27_8655_rational) | ⟨24×27×27⟩ | 8655 | 9000 | 345 | ⟨27×27×27:9233⟩ | `I0`, `I0`, `I0` | 2, 5, 11, 41 | 2.783873 (2.795875) | 2026-11-21 |
| [25x25x26_7943_rational](large/25x25x26_7943_rational) | ⟨25×25×26⟩ | 7943 | 8051 | 108 | ⟨26×26×26:8051⟩ | `J0`, `K0` | 2, 5, 11, 41 | 2.778523 (2.782702) | 2026-11-20 |
| [25x26x26_7997_rational](large/25x26x26_7997_rational) | ⟨25×26×26⟩ | 7997 | 8051 | 54 | ⟨26×26×26:8051⟩ | `J0` | 2, 5, 11, 41 | 2.769417 (2.771491) | 2026-11-20 |
| [25x26x27_8345_rational](large/25x26x27_8345_rational) | ⟨25×26×27⟩ | 8345 | 8701 | 356 | ⟨27×27×27:9233⟩ | `I0`, `J0`, `I0` | 2, 5, 11, 41 | 2.771798 (2.784622) | 2026-11-21 |
| [25x27x27_8743_rational](large/25x27x27_8743_rational) | ⟨25×27×27⟩ | 8743 | 9233 | 490 | ⟨27×27×27:9233⟩ | `I0`, `I0` | 2, 5, 11, 41 | 2.775382 (2.792057) | 2026-11-21 |
| [25x28x28_9658_rational](large/25x28x28_9658_rational) | ⟨25×28×28⟩ | 9658 | 9846 | 188 | ⟨28×28×28:9846⟩ | `J0`, `J0`, `J0` | 2, 3, 5, 11 | 2.785170 (2.791022) | 2026-11-21 |
| [26x26x27_8437_rational](large/26x26x27_8437_rational) | ⟨26×26×27⟩ | 8437 | 8727 | 290 | ⟨27×27×27:9233⟩ | `I0`, `J0` | 2, 5, 11, 41 | 2.764071 (2.774404) | 2026-11-21 |
| [26x27x27_8828_rational](large/26x27x27_8828_rational) | ⟨26×27×27⟩ | 8828 | 9233 | 405 | ⟨27×27×27:9233⟩ | `I0` | 2, 5, 11, 41 | 2.767278 (2.780940) | 2026-11-21 |
| [26x27x28_9652_rational](large/26x27x28_9652_rational) | ⟨26×27×28⟩ | 9652 | 9794 | 142 | ⟨28×28×28:9846⟩ | `J0`, `J0`, `K0` | 2, 3, 5, 11, 23 | 2.784177 (2.788609) | 2026-11-21 |
| [26x28x28_9730_rational](large/26x28x28_9730_rational) | ⟨26×28×28⟩ | 9730 | 9846 | 116 | ⟨28×28×28:9846⟩ | `J0`, `J0` | 2, 3, 5, 11, 23 | 2.776406 (2.779990) | 2026-11-21 |
| [26x29x29_10555_rational](large/26x29x29_10555_rational) | ⟨26×29×29⟩ | 10555 | 11203 | 648 | ⟨29×29×29:11203⟩ | `I0`, `I0`, `I0` | 2, 3, 5, 11 | 2.781340 (2.799228) | 2026-11-21 |
| [27x27x28_9730_rational](large/27x27x28_9730_rational) | ⟨27×27×28⟩ | 9730 | 9846 | 116 | ⟨28×28×28:9846⟩ | `J0`, `K0` | 2, 3, 5, 11 | 2.776022 (2.779605) | 2026-11-21 |
| [27x28x28_9788_rational](large/27x28x28_9788_rational) | ⟨27×28×28⟩ | 9788 | 9846 | 58 | ⟨28×28×28:9846⟩ | `J0` | 2, 3, 5, 11 | 2.767676 (2.769456) | 2026-11-21 |
| [27x28x29_10191_rational](large/27x28x29_10191_rational) | ⟨27×28×29⟩ | 10191 | 10602 | 411 | ⟨29×29×29:11203⟩ | `I0`, `J0`, `I0` | 2, 3, 5, 11 | 2.770070 (2.781937) | 2026-11-21 |
| [27x29x29_10648_rational](large/27x29x29_10648_rational) | ⟨27×29×29⟩ | 10648 | 11203 | 555 | ⟨29×29×29:11203⟩ | `I0`, `I0` | 2, 3, 5, 11 | 2.773499 (2.788695) | 2026-11-21 |
| [27x30x30_11699_rational](large/27x30x30_11699_rational) | ⟨27×30×30⟩ | 11699 | 11889 | 190 | ⟨30×30×30:11889⟩ | `J0`, `J0`, `J0` | 2, 3, 7, 13 | 2.782841 (2.787627) | 2026-11-21 |
| [28x28x29_10290_rational](large/28x28x29_10290_rational) | ⟨28×28×29⟩ | 10290 | 10630 | 340 | ⟨29×29×29:11203⟩ | `I0`, `J0` | 2, 3, 5, 11 | 2.762919 (2.772640) | 2026-11-21 |
| [28x29x29_10739_rational](large/28x29x29_10739_rational) | ⟨28×29×29⟩ | 10739 | 11203 | 464 | ⟨29×29×29:11203⟩ | `I0` | 2, 3, 5, 11 | 2.766015 (2.778621) | 2026-11-21 |
| [28x29x30_11682_rational](large/28x29x30_11682_rational) (no file) | ⟨28×29×30⟩ | 11682 | 11863 | 181 | ⟨30×30×30:11889⟩ | `J0`, `J0`, `K0` | 2, 3, 7, 13 | 2.781730 (2.786297) | 2026-11-21 |
| [28x30x30_11765_rational](large/28x30x30_11765_rational) (no file) | ⟨28×30×30⟩ | 11765 | 11889 | 124 | ⟨30×30×30:11889⟩ | `J0`, `J0` | 2, 3, 7, 13 | 2.774520 (2.777624) | 2026-11-21 |
| [28x31x31_12710_rational](large/28x31x31_12710_rational) | ⟨28×31×31⟩ | 12710 | 13433 | 723 | ⟨31×31×31:13433⟩ | `I0`, `I0`, `I0` | 2, 3, 7, 13 | 2.779405 (2.795677) | 2026-11-21 |
| [29x29x30_11765_rational](large/29x29x30_11765_rational) (no file) | ⟨29×29×30⟩ | 11765 | 11889 | 124 | ⟨30×30×30:11889⟩ | `J0`, `K0` | 2, 3, 7, 13 | 2.774195 (2.777298) | 2026-11-21 |
| [29x30x30_11827_rational](large/29x30x30_11827_rational) (no file) | ⟨29×30×30⟩ | 11827 | 11889 | 62 | ⟨30×30×30:11889⟩ | `J0` | 2, 3, 7, 13 | 2.766497 (2.768040) | 2026-11-21 |
| [29x30x31_12289_rational](large/29x30x31_12289_rational) | ⟨29×30×31⟩ | 12289 | 12759 | 470 | ⟨31×31×31:13433⟩ | `I0`, `J0`, `I0` | 2, 3, 7, 13 | 2.768874 (2.779910) | 2026-11-21 |
| [29x31x31_12809_rational](large/29x31x31_12809_rational) | ⟨29×31×31⟩ | 12809 | 13433 | 624 | ⟨31×31×31:13433⟩ | `I0`, `I0` | 2, 3, 7, 13 | 2.772151 (2.786092) | 2026-11-21 |
| [29x32x32_13994_rational](large/29x32x32_13994_rational) (no file) | ⟨29×32×32⟩ | 13994 | 14196 | 202 | ⟨32×32×32:14196⟩ | `J0`, `J0`, `J0` | 2, 7, 13, 53 | 2.780833 (2.785008) | 2026-11-21 |
| [30x30x31_12395_rational](large/30x30x31_12395_rational) | ⟨30×30×31⟩ | 12395 | 12789 | 394 | ⟨31×31×31:13433⟩ | `I0`, `J0` | 2, 3, 7, 13 | 2.762221 (2.771392) | 2026-11-21 |
| [30x31x31_12906_rational](large/30x31x31_12906_rational) | ⟨30×31×31⟩ | 12906 | 13433 | 527 | ⟨31×31×31:13433⟩ | `I0` | 2, 3, 7, 13 | 2.765203 (2.776895) | 2026-11-21 |
| [30x31x32_13974_rational](large/30x31x32_13974_rational) (no file) | ⟨30×31×32⟩ | 13974 | 14196 | 222 | ⟨32×32×32:14196⟩ | `J0`, `J0`, `K0` | 2, 7, 13, 53 | 2.779835 (2.784426) | 2026-11-21 |
| [30x32x32_14064_rational](large/30x32x32_14064_rational) (no file) | ⟨30×32×32⟩ | 14064 | 14196 | 132 | ⟨32×32×32:14196⟩ | `J0`, `J0` | 2, 7, 13, 53 | 2.773158 (2.775870) | 2026-11-21 |
| [31x31x32_14064_rational](large/31x31x32_14064_rational) (no file) | ⟨31×31×32⟩ | 14064 | 14196 | 132 | ⟨32×32×32:14196⟩ | `J0`, `K0` | 2, 7, 13, 53 | 2.772878 (2.775590) | 2026-11-21 |
| [31x32x32_14130_rational](large/31x32x32_14130_rational) (no file) | ⟨31×32×32⟩ | 14130 | 14196 | 66 | ⟨32×32×32:14196⟩ | `J0` | 2, 7, 13, 53 | 2.765740 (2.767089) | 2026-11-21 |
<!-- large:end -->

<!-- products:begin -->
#### Larger formats: shared-factor products, and deletions from them

189 formats with a dimension above 16, each below Sedoglavic's table of 2026-11-15 and none implied by that table
together with the other schemes of this repository (by taking a sub-format, splitting a dimension or a Kronecker
product).  Until 2026-11-28 this list had 910 schemes (683 products, 227 deletions); the 721 others were removed
then because a rank published before we found them, which we had not compared with, was as low or lower: see
[the update of 2026-11-28](#update-of-2026-11-28).  The full table is [products/INDEX.md](products/INDEX.md);
the largest gains are below.

- **Products (4 formats, below the table by 20 to 131 products, 265 in total).**  Each is a Kronecker product of
  a base scheme with a second format, the block sizes, in which every group of base products that share a factor
  is replaced by one scheme of a larger format (a worked example is in
  [the method section](#the-schemes-of-products-shared-factor-products)).  This is the serendipitous product as Perminov defines and uses it in
  [arXiv:2606.02480](https://arxiv.org/abs/2606.02480) (Section 2.5), where he attributes it to Smith and its
  general form to Sedoglavic; the base schemes come from Perminov's catalog.  The method and the base schemes are
  theirs.  Ours is a screen in which every rank is the rank of a scheme we hold or can build, a builder that
  carries out each plan, and the exact check of the result.
- **Deletions (185 formats, below the table by 1 to 97, 3,805 in total).**  One index deleted from a product scheme
  (two for three of them), followed by LITA's 2-reduction, as for the schemes of `large/`.  Part of each gain is
  inherited from the product scheme; "Own" in the table is what the deletion adds beyond what the table and our
  other schemes imply (1 to 67).
- **Coefficients.**  Products: 3 integer, 1 over ℤ[1/2], 0 with other denominators.  Deletions: 64 integer,
  58 over ℤ[1/2], 63 with other denominators.  "Invertible" lists the primes that occur in denominators.
- **Form.**  Compressed JSON in [products/](products), one folder per scheme with its build plan or deletion path
  and its certificate: see [Files](#files).  Each was certified by evaluating every Brent equation in exact integer
  arithmetic ([checks/check_products.log](checks/check_products.log)).
- **Exponents.**  None is near a record: the lowest is 2.7886 (⟨9×17×18⟩:1576), against 2.7743 for ⟨3×3×6:40⟩.

The products, largest relative gain first.  "Base scheme" is the catalog scheme the product starts from.  "Block
sizes" ⟨p×q×s⟩ is the second format: every entry of A becomes a p×q block, every entry of B a q×s block and every
entry of C a p×s block.  Position by position the two multiply to the format: ⟨11×4×3⟩ with blocks ⟨1×3×6⟩ is
⟨11×12×18⟩.  Every scheme is stored with its dimensions in that order; the catalog file may hold the base scheme
with its dimensions in another order (here ⟨3×4×11⟩), and the plan says how it is turned.

| Format | Rank | Table | Gain | Base scheme | Block sizes | Invertible | Exponent (table's) |
|---|---|---|---|---|---|---|---|
| [⟨21×26×30⟩](products/21x26x30_8827_dyadic) | 8827 | 8958 | 131 (1.5%) | ⟨7×13×5:325⟩ | ⟨3×2×6⟩ | 2 | 2.8089 (2.8134) |
| [⟨14×20×26⟩](products/14x20x26_4229_integer) | 4229 | 4290 | 61 (1.4%) | ⟨7×5×13:325⟩ | ⟨2×4×2⟩ | none | 2.8168 (2.8216) |
| [⟨10×26×28⟩](products/10x26x28_4237_integer) | 4237 | 4290 | 53 (1.2%) | ⟨5×13×7:325⟩ | ⟨2×2×4⟩ | none | 2.8174 (2.8216) |
| [⟨10×21×26⟩](products/10x21x26_3266_integer) | 3266 | 3286 | 20 (0.6%) | ⟨5×7×13:325⟩ | ⟨2×3×2⟩ | none | 2.8208 (2.8230) |

Largest own gains among the deletions, relative to the table's rank.  "From" is the product scheme and the
deleted index, named as for `large/`: in ⟨m×k×n⟩, `I17` removes row 17 of A (and of C), `J17` the inner index 17 (a
column of A with the matching row of B) and `K17` column 17 of B, counted from 0.  So ⟨12×13×18:1662⟩, `K17` is
that scheme without the last column of B, a scheme for ⟨12×13×17⟩.  The source is written in the orientation in
which the deletion leaves the dimensions sorted, so it can be a product scheme turned: ⟨12×11×18:1400⟩ is the
⟨11×12×18⟩ product of the method section.  A deletion's product scheme need not be listed itself (most are
not, since Perminov's list has their ranks); its folder holds the plan that builds it.

| Format | Rank | Table | Gain | Own | From | Invertible | Exponent (table's) |
|---|---|---|---|---|---|---|---|
| [⟨6×17×28⟩](products/6x17x28_1741_dyadic) | 1741 | 1796 | 55 | 47 | ⟨6×18×28:1788⟩, `J17` | 2 | 2.8134 (2.8251) |
| [⟨12×13×17⟩](products/12x13x17_1617_dyadic) | 1617 | 1655 | 38 | 38 | ⟨12×13×18:1662⟩, `K17` | 2 | 2.8117 (2.8206) |
| [⟨11×11×18⟩](products/11x11x18_1352_dyadic) | 1352 | 1383 | 31 | 31 | ⟨12×11×18:1400⟩, `I11` | 2 | 2.8139 (2.8227) |
| [⟨9×14×24⟩](products/9x14x24_1809_dyadic) | 1809 | 1856 | 47 | 41 | ⟨9×15×24:1873⟩, `J14` | 2 | 2.8077 (2.8173) |
| [⟨11×12×17⟩](products/11x12x17_1369_dyadic) | 1369 | 1410 | 41 | 31 | ⟨11×12×18:1400⟩, `K17` | 2 | 2.8079 (2.8193) |
| [⟨8×17×30⟩](products/8x17x30_2454_dyadic) | 2454 | 2509 | 55 | 55 | ⟨8×18×30:2526⟩, `J17` | 2 | 2.8166 (2.8246) |
| [⟨13×19×21⟩](products/13x19x21_3098_integer) | 3098 | 3171 | 73 | 67 | ⟨13×20×21:3165⟩, `J19` | none | 2.8192 (2.8274) |
| [⟨9×11×23⟩](products/9x11x23_1371_dyadic) | 1371 | 1419 | 48 | 29 | ⟨9×11×24:1400⟩, `K0` | 2 | 2.8031 (2.8165) |
| [⟨9×17×17⟩](products/9x17x17_1542_dyadic) | 1542 | 1574 | 32 | 32 | ⟨9×18×18:1600⟩, `K0`, `J6` | 2 | 2.8005 (2.8084) |
| [⟨6×17×27⟩](products/6x17x27_1693_rational) | 1693 | 1728 | 35 | 35 | ⟨6×18×27:1738⟩, `J17` | 2, 11 | 2.8157 (2.8235) |

Five of the deletions start from the plain Kronecker product of ⟨3×3×6:40⟩ with ⟨3×6×3:40⟩, a scheme for
⟨9×18×18⟩ of rank 40 · 40 = 1600, which ties the table: ⟨9×17×18⟩ 1576 (table 1591), ⟨8×18×18⟩ 1560 (table 1575), ⟨9×17×17⟩ 1542 (table 1574), ⟨9×16×18⟩ 1537 (table 1560), ⟨7×18×18⟩ 1424 (table 1425).
<!-- products:end -->

#### Larger formats: oblique deletions and constructions (2026-11-29)

462 records found on 2026-11-29, in two folders with a full table each; see [the update of
2026-11-29](#update-of-2026-11-29-462-rank-records) for what "previous" means and the largest gains.

| Folder | Records | Below the previous best | Integer / ℤ[1/2] / other rational | Formats | Scheme files |
|---|---|---|---|---|---|
| [oblique/](oblique/INDEX.md) | 180 | 1 to 272 products, 7,281 in all | 8 / 48 / 124 | dimensions 3 to 32; all but ⟨13×14×15⟩ have one above 16 | 168 stored; 12 rebuilt by `rebuild.sh` |
| [constructions/](constructions/INDEX.md) | 282 | 1 to 187 products, 9,006 in all | 0 / 32 / 250 | dimensions 3 to 32, each with one above 16 | all rebuilt by `rebuild.sh` |

`oblique/` holds deletions along general directions (Haotian He's move) from LITA's squares, from one square of
Perminov's catalog and from Kronecker products of small schemes, each followed by LITA's 2-reduction.
`constructions/` holds direct sums, sub-formats and orientations of certified schemes: ours, Perminov's catalog's,
and Sedoglavic's and He's.  The schemes are compared with the sources as read on 2026-11-29, not with the table of
2026-11-15 that the tables above use.

#### Superseded by the schemes above

| Scheme | Format | Rank | Superseded by | Valid over | Found |
|---|---|---|---|---|---|
| [13x14x14_1564_rational](schemes/13x14x14_1564_rational) | ⟨13×14×14⟩ | 1564 | 13x14x14_1538 | 2 and 5 invertible | 2026-11-11 |
| [13x15x15_1763_rational](schemes/13x15x15_1763_rational) | ⟨13×15×15⟩ | 1763 | 13x15x15_1762 | 2, 5 and 17 invertible | 2026-11-10 |
| [15x16x16_2202_rational](schemes/15x16x16_2202_rational) | ⟨15×16×16⟩ | 2202 | 15x16x16_2200 | 2, 3 and 5 invertible | 2026-11-11 |

These three were records when found (against 1579 / 1582, 1776 / 1776 and 2220 / 2223).  They stay here because
PLinOpt's `data/` and, for the first two, Perminov's catalog hold them under these names.

### Near records

| Scheme | Format | What it is | Record | Valid over | Exponent | Found | Lean proof |
|---|---|---|---|---|---|---|---|
| [4x4x4_48_201-balanced](schemes/4x4x4_48_201-balanced) | ⟨4×4×4:48⟩ | a second 201: 56 + 56 + 89, 197 additions and 4 halvings | 201 (ties) | rings in which 2 is invertible | 2.792481 | 2026-10-21 | none |
| [4x4x4_47_mod_2_167](schemes/4x4x4_47_mod_2_167) | ⟨4×4×4:47⟩ | 167 XORs: 44 + 49 + 74, in Kauers and Moosbauer's class | 166 | characteristic 2 | 2.777294 | 2026-10-17 | none |
| [12x13x13_1275_rational](schemes/12x13x13_1275_rational) | ⟨12×13×13⟩ | rank 1275; 12,287 additions + 3,144 scalings | 1274 (table and catalog) | 2, 3 and 13 invertible | 2.817157 (record 2.816848) | 2026-11-11 | none |

## Conventions

**Format and rank.** ⟨m×k×n:r⟩ multiplies an m×k matrix A by a k×n matrix B with r multiplications.  The A side
forms one linear combination of A's entries for each product, the B side one of B's entries, and the C side recovers
the entries of C = AB as linear combinations of the products.

**Operations.** Additions are binary additions and subtractions; a negation is free.  Scalings are multiplications or
divisions by a constant other than ±1.  Over F₂ every addition is an XOR.  The counts are those of PLinOpt's
`OpCount.sh` on the programs in each folder, written A side + B side + C side.  For the rectangular schemes the
programs come from one quick heuristic pass (see [the rectangular schemes](#the-rectangular-schemes-projection-and-2-reduction)),
so their counts are upper bounds that more optimization would lower.

**Exponent.** 3 ln r / ln(mkn), as in the complexity column of fmm.univ-lille.fr: composing the scheme with its two
cyclic rotations gives a scheme for ⟨mkn×mkn×mkn:r³⟩, and recursion on it multiplies N×N matrices in O(N^ω) for this
ω.  For a square format ⟨n×n×n:r⟩ it is log_n r.  Used recursively, a square scheme whose three maps take q
operations multiplies N×N matrices in (1 + q/(r − n²)) N^ω + O(N²) operations, so q fixes the leading constant: 4.93
for the 55, 4.64 for KS-51 (plus O(N² log N) for its basis changes), 7.28 for the 201 and 6.35 for the 166.

**Rings and fields.** Where a scheme works depends on its coefficients:

- integer coefficients: every ring;
- coefficients in ℤ[1/2]: every ring in which 2 is invertible, such as ℚ, ℝ, ℂ and F_p for odd p;
- rational coefficients whose denominators have the prime factors p₁, …, p_k: every ring in which those primes are
  invertible; for the finite fields F_p, every prime p other than p₁, …, p_k;
- coefficients in F₂: every ring of characteristic 2, such as F₂, F₄ and F_{2^k}.

In every scheme each product keeps its A factor on the left, so the schemes also work over non-commutative rings, in
particular on block matrices, which is what recursion needs.  The exact Brent equations are what guarantee this; the
rectangular schemes were also run on matrices whose entries are 2×2 integer matrices.

Rank 47 for ⟨4×4×4⟩ is known only in characteristic 2.  In characteristic 0 the best known rank is 48.

## Files

Each folder holds `NAME_L.sms`, `NAME_R.sms` and `NAME_P.sms` and a program `.slp` for each, in PLinOpt's
conventions:

- `L` is r × (mk) and gives the A factor of each product from vec(A), `R` is r × (kn) on vec(B), and `P` is (mn) × r
  and gives vec(C) from the products, all vectors row-major.
- `.sms`: a header `rows cols R` (`M` in the F₂ files), then one line `i j value` per nonzero entry, 1-based, with
  integer or `a/b` values, and a final `0 0 0`.  A first line starting with `#` is a comment.
- `.slp`: one assignment per line; inputs are `i0, i1, …`, outputs `o0, o1, …`, and other names are temporaries.
- KS-51 is in alternative-basis form, in the same layout as PLinOpt's `4x4x4_48_204-16ALT/CoB` files:
  `-CoB_{L,R,P}` are the basis changes, `-ALT_{L,R,P}` the core, and L = ALT_L·CoB_L, R = ALT_R·CoB_R,
  P = CoB_P·ALT_P.  The plain `_L/_R/_P` files of that folder are these products: the scheme in the standard basis,
  whose programs take 62 additions.
- The rectangular schemes are also given as `.json.gz` in the JSON layout of Perminov's catalog (fields `n`, `m`, `u`,
  `v`, `w`; w indexes C transposed).

`large/` is different.  Each folder there holds:

- `SHAPE_mRANK_Q.json.gz`: the scheme in the JSON layout of Perminov's catalog (`n`, `m`, `u`, `v`, `w`; u on A and
  v on B row-major, w on C transposed, index k·n₀ + i), with sparse rows `[{"index": i, "value": v}, …]` and values
  that are integers or `"a/b"` strings.  `n` is the format as the scheme stands, a permutation of the sorted format
  in the folder name.  A `note` field names the LITA file and the deletions.
- `path_1.json`, `path_2.json`, …: one file per deletion, from LITA's square down to the scheme, with the deleted
  index, the direction of every reduction step and the products dropped.  `tools/kronexact replay` redoes a path
  exactly.
- `certificate.log`: the output of the last replay and of the exact check.

[large/index.json](large/index.json) is the table of the index in machine-readable form.  PLinOpt `.sms` files of
these schemes would be tens of megabytes each, so they are not included.

`products/` has one folder per scheme, named like those of `large/`:

- `SHAPE_mRANK.json.gz`: the scheme, in the same layout as in `large/`, with its dimensions in the order of the
  folder name.
- For a product, `plan.json`: the base scheme, the block sizes (the second format) and, for every group of base
  products that share a factor, the products in it and the scheme that replaces it, each given down to files.  A file node names a file of Perminov's
  catalog at commit f70078c by its path there (`"catalog"`) or a file of this repository by its path from the
  plan's folder (`"here"`); a `trivial` node is the schoolbook scheme of a format.  The plan forms the product with
  the base scheme as its file has it and ends with the rotations and transpositions that sort the dimensions.
  `tools/kronexact build plan.json OUT --catalog DIR` carries it out.
- For a deletion, `source_plan.json` (the plan of the product scheme it starts from) and `path_1.json` (the
  deletions and their reductions, as in `large/`).  `tools/kronexact replay source_plan.json path_1.json OUT
  --catalog DIR` builds the product scheme and redoes the path.
- `certificate.log`: the output of that build or replay, which ends with the exact check.

`products/base/` holds the one base scheme that is in neither place.
[products/index.json](products/index.json) and [products/INDEX.md](products/INDEX.md) are the full table.

`oblique/` has one folder per scheme, named like those of `large/`:

- `path_1.json`: the oblique deletions and their reductions.  A deletion token `SLOT@VEC` (or `SLOT@VEC~VEC`) deletes
  along the direction VEC (`index:value|…`) instead of a single index.  `"source"` names the scheme the path starts
  from: `source_plan.json` in the same folder (a Kronecker product), a LITA square as `tools/lita_npz2json.py` names
  it, or `catalog:PATH`, a file of Perminov's catalog at commit f70078c.
- `source_plan.json`, for a product source: its build plan, in the form of `products/`.
- `certificate.log`: the output of the replay, which ends with the exact check.
- `SHAPE_mRANK_Q.json.gz`: the scheme, as found (`n` may be a permutation of the sorted format, as in `large/`),
  when it is at most 10 MB compressed; otherwise `rebuild.sh` (below).

`oblique/base/` holds the two PLinOpt schemes that product plans use and that are nowhere else here.

`constructions/` has one folder per scheme, named the same way:

- `plan.json`: the build plan (`sum`, `sub`, `orient`, `prod` and `trivial` nodes down to files), with file nodes as
  in `products/`.  A file of `external/` (a scheme of Sedoglavic's or He's, not stored here) also carries `"fetch"`,
  its URL, and `"convert"`, the converter in `tools/` that turns it into the catalog layout.  A file of `oblique/`
  also carries `"replay"`, the path that rebuilds it when its file is not stored.
- `certificate.log`: the output of the build, which ends with the exact check.
- `rebuild.sh`.

`rebuild.sh`, in every folder of `constructions/` and in the 12 folders of `oblique/` without a scheme file, runs
`tools/rebuild.py` on its folder (run [`./setup.sh`](#setup) once first).  That fetches the inputs into `cache/`, from fixed commits and the URLs of
[external.json](external.json).  It rebuilds any file-less leaf first, runs kronexact and writes the scheme to
`SHAPE_mRANK_Q.json` in the folder with the log in `rebuild.log`; `cache/`, `external/`, the rebuilt schemes and the
logs are not tracked.  It then requires the factors to be byte for byte those of the scheme certified on 2026-11-29:
`sha256_factors` in the section's `index.json` is the SHA-256 of a scheme file from `"u":[` to its end.
`index.json` and `INDEX.md` in each folder are the full table.

## Setup

```sh
./setup.sh            # find or install what the tools need, build tools/kronexact, run a smoke test
./setup.sh --check    # only report what is there and what is missing
```

The Python tools need Python 3.8 or later and nothing beyond its standard library; `tools/kronexact` needs Rust 1.85
or later and a C linker.  `setup.sh` (macOS and Linux) looks for a good enough Python and for cargo.  If one is
missing it offers to install it into your home folder, without sudo and without editing your shell profile: Python
through [uv](https://docs.astral.sh/uv/), Rust through [rustup](https://rustup.rs).  With `--yes` it does so
without asking.  It cannot install a C linker or curl, which need an administrator: on macOS run
`xcode-select --install`, on Linux install `build-essential` or `gcc`, and `curl`.  The Python it finds is recorded
in `tools/.python`; `tools/py` runs it, and the scripts here (`rebuild.sh`, `tools/check_*.sh`) use `tools/py`.
Where the commands below say `python3`, `tools/py` works too.

## Checking

```sh
python3 tools/check_scheme.py schemes/4x4x4_48_201/4x4x4_48_201
python3 tools/check_scheme.py --mod 2 schemes/4x4x4_47_mod_2_166/4x4x4_47_mod_2_166
tools/check_all.sh                              # every scheme, Python standard library only
PLINOPT=/path/to/plinopt tools/check_all.sh     # also PLinOpt's SLPchecker, MMchecker and ALTchecker
python3 tools/ring_slp.py --check schemes/4x11x14_426_integer/4x11x14_426_integer   # programs against their matrices
tools/check_large.sh                            # large/: random matrices modulo four primes, standard library only
cargo build --release --manifest-path tools/kronexact/Cargo.toml
EXACT=1 tools/check_large.sh                    # large/: also every Brent equation, in exact integers
tools/check_large.sh products                   # products/: random matrices modulo four primes
EXACT=1 tools/check_large.sh products           # products/: also every Brent equation, in exact integers
EXACT=1 tools/check_large.sh -j 10 oblique      # oblique/, ten files at a time
constructions/6x8x27_854_dyadic/rebuild.sh      # fetch the inputs, build, certify, compare with the certified scheme
python3 tools/rebuild.py --all constructions    # every scheme of constructions/ (likewise oblique/ for its large ones)
python3 tools/fetch_external.py                 # only the Sedoglavic and He schemes that constructions/ plans use
tools/kronexact/target/release/kronexact replay SOURCE oblique/X/path_1.json OUT.json --catalog CATALOG_ROOT
tools/kronexact/target/release/kronexact build constructions/X/plan.json OUT.json --catalog CATALOG_ROOT
```

[checks/check_oblique.log](checks/check_oblique.log) is the exact check of every scheme file stored in `oblique/`, and
[checks/check_constructions.log](checks/check_constructions.log) the same check of the 272 construction schemes of at
most 10 MB, run on 2026-11-29 before those files were replaced by `rebuild.sh` (update of 2026-11-29).  For
`replay`, SOURCE is what `path_1.json` names: `source_plan.json` in the same folder (kronexact builds it first), a
LITA square written by `tools/lita_npz2json.py`, or `catalog:PATH`, a file of Perminov's catalog at f70078c.

`check_scheme.py` checks the 3×3 and 4×4 schemes against the Brent equations, exactly: every coefficient of the
trilinear form (729 or 4,096 of them) must be right, modulo 2 for the F₂ schemes.  The rectangular schemes are too big
for that in plain Python, so it runs them on random integer matrices with entries up to 10⁹ in exact rational
arithmetic, where a wrong scheme passes a trial with probability below 10⁻⁶.  Every run also changes one coefficient
and requires the check to fail.  For every scheme whose programs are plain sums, `check_all.sh` also runs
`ring_slp.py --check`: it evaluates each program symbolically, requires it to equal its matrix exactly, and requires
every division to be by a prime that occurs in a denominator of that matrix.
[checks/check_all.log](checks/check_all.log) is the output of the last full run with PLinOpt.

The rectangular schemes were verified exactly against the Brent equations when they were found.  Two independent
routes were used: an exact modular contraction with a bound on the entries, and an integer contraction after clearing
denominators.  The logs of those runs, with the pivots of each reduction, are in
[checks/discovery](checks/discovery): every one ends with the output verifying exactly and the corrupted copy
rejected.

### Lean proofs

```sh
cd lean
lake exe cache get    # prebuilt Mathlib
lake build
```

Lean 4.33.0 and Mathlib v4.33.0, pinned in `lean-toolchain` and `lake-manifest.json`.  After the Mathlib cache the
build takes about 2 minutes, most of it `Ring_4x4_48_201.lean`.  No proof uses `sorry`, and the build prints the
axioms of each headline theorem.

| Theorem | File | Statement | Axioms |
|---|---|---|---|
| `Matmul55.correct` | [Correct.lean](lean/Mm/Correct.lean) | the 55-addition program's 9 outputs are the entries of AB, over any ring, commutative or not | `propext` |
| `Matmul55.scheme_eq_mul` | [Matrix.lean](lean/Mm/Matrix.lean) | `scheme A B = A * B` for 3×3 matrices in Mathlib's `Matrix` API | the standard three |
| `Ring51.correct` | [Ring51.lean](lean/Mm/Ring51.lean) | KS-51, basis changes included, computes AB over any ring | `propext` |
| `Ring51.rank23_add51_scheme_eq_mul` | [Ring51.lean](lean/Mm/Ring51.lean) | the same as a `Matrix` function | the standard three |
| `Matmul48_201.correct` | [Correct48_201.lean](lean/Mm/Correct48_201.lean) | the 201 programs compute AB over every commutative ring with an `h` such that `2 * h = 1` | `propext`, `Quot.sound` |
| `Ring48_201.rank48_op201_scheme_eq_mul` | [Ring_4x4_48_201.lean](lean/Mm/Ring_4x4_48_201.lean) | `rank48_op201_scheme h A B = A * B` for 4×4 matrices over the same rings | the standard three |

The standard three axioms are `propext`, `Classical.choice` and `Quot.sound`.  The Lean files are copies of
[proof/Mm](https://github.com/gsidebottom/logic/tree/master/proof/Mm) in the logic repository, where their
generators live.  Their docstrings name paths in that repository.  The 201 proofs are about exactly the programs in
[schemes/4x4x4_48_201](schemes/4x4x4_48_201).

## The schemes

### 3x3x3_23_55: 55 additions for ⟨3×3×3:23⟩

23 multiplications and 55 additions, 13 on the A side, 14 on the B side and 28 on the C side, with coefficients 0
and ±1 and no change of basis.  When it was found the record was 56 (Yinqi Sun,
[arXiv:2604.27645](https://arxiv.org/abs/2604.27645), April 2026), after a chain 60, 59, 58, 56 driven by greedy
common-subexpression elimination.

How it was found (2026-07-05): we started from Perminov's 58-addition scheme cn122
([arXiv:2512.21980](https://arxiv.org/abs/2512.21980)), whose de Groote class is `i19w225c4efh` in the
Heule–Kauers–Seidl database, and minimized each side exactly.  The two input sides were done by exact chain
covering: iterative deepening over helper values, on Sun's chain-covering structure.  The output side was done
through the transposition principle: an addition-only map W costs as many additions as its transpose plus (inputs −
outputs), and the transpose of the 9×23 output map is small enough to minimize exactly.  Greedy elimination leaves
one addition on the output side; the exact minimum gives 13 + 14 + 28.  In October 2026 an exact count over every
point of every class in the database showed that this class is the only one that reaches 55.

Paper: [arXiv:2610.27451](https://arxiv.org/abs/2610.27451).  Artifacts: Zenodo,
[doi:10.5281/zenodo.21240904](https://doi.org/10.5281/zenodo.21240904).

### 3x3x3_23_ks51: 51 additions per recursive step for ⟨3×3×3:23⟩

In the alternative-basis model of Karstadt and Schwartz, A and B are transformed to a new basis once, the core scheme
recurses in that basis, and C is transformed back once.  Here the core takes 12 + 13 + 26 = 51 additions per recursive step;
the C side is the transpose of a 12-addition chain plus 23 − 9 = 14.  The basis changes take 4, 4 and 3 additions on
3×3 blocks, O(N² log N) in total.  All three are unimodular integer maps, so the scheme works over every ring.  Used
once, without recursion, the scheme in the standard basis takes 62 additions.

How it was found (2026-10-11): an exact free-basis minimization of each side, whose negative answers are exhaustion
proofs, was swept over the classes of the Heule–Kauers–Seidl database of rank-23 schemes.  Class `i12w211c23fg` has
exact sides 12, 13 and 12 over F₂, the last counted through its transpose, which gives 12 + 13 + (12 + 14) = 51.
An exact signed search then found a sign assignment valid over the integers, and the basis-change cost was reduced to 11 the next day.  The 51 is optimal for this class.  Exactly
four classes of the database reach 51, and none reaches 50.

Stapleton and Perminov posted a 51 first, on a different scheme ([arXiv:2609.32388](https://arxiv.org/abs/2609.32388),
2026-09-26), so this ties the record.  Both are one below Nielsen's 52
([arXiv:2609.06588](https://arxiv.org/abs/2609.06588)).

Paper: [arXiv:2611.12907](https://arxiv.org/abs/2611.12907).  Artifacts: Zenodo,
[doi:10.5281/zenodo.23305910](https://doi.org/10.5281/zenodo.23305910) (all versions).

### 4x4x4_48_201: 201 operations for ⟨4×4×4:48⟩ over ℤ[1/2]

48 multiplications.  The A side takes 53 additions and 2 halvings, the B side 55 and 2, the C side 89 additions: 197
additions and 4 multiplications by 1/2.  No line of the programs is a negation, so the count is the same when sign
changes are charged.  Used recursively it costs (7 + 9/32) N^2.7925 + O(N²) operations.

Previous best: 202 by Ruchit Patel's value-set search
([rp440/matmul-4x4-48-202](https://github.com/rp440/matmul-4x4-48-202), October 2026) and 204 published by Dumas,
Pernet, Sedoglavic, Stapleton and Tichavský (2026), both in the same class.  The class is the member t = 1/4 of Li,
Wang and Hu's one-parameter curve of rational rank-48 classes.

How it was found (2026-10-21): annealing over the class's symmetry orbit for representatives with a low operation
floor and few non-unit coefficients, then a Rust reimplementation of Patel's large-neighbourhood search, seeded from
the matrices alone, with the C side optimized through its transpose.  About twenty representatives reach 201 and none
we tried goes lower.  A SAT encoding shows that no recombination of the programs found by then reaches 200.

Also in PLinOpt as `data/4x4x4_48_201` ([jgdumas/plinopt#23](https://github.com/jgdumas/plinopt/pull/23), merged
2026-10-22), where J.-G. Dumas later compacted the programs.  The files here are the ones we submitted.

### 4x4x4_48_201-balanced: a second 201

201 = 56 + 56 + 89: 54 additions and 2 halvings on each input side, 89 additions on the C side.  Found 2026-10-21 by
the same search, from another representative of the same class.  Its programs have 22
lines that are negations, which are free in this count.  Also in PLinOpt as `data/4x4x4_48_201-balanced`
([jgdumas/plinopt#36](https://github.com/jgdumas/plinopt/pull/36), merged 2026-10-31), where J.-G. Dumas changed signs
within products so that no line is a negation.  The files here are the ones we submitted.  The Lean proofs are about
the 55 + 57 + 89 scheme above, not this one.

### 4x4x4_47_mod_2_166: 166 XORs for ⟨4×4×4:47⟩ over F₂

47 multiplications over F₂ with 44 + 48 + 74 = 166 XORs, and a second scheme of the same class with 43 + 48 + 75
(`4x4x4_47_mod_2_166b_*`).  Previous best: our 167 below, and 170 for PLinOpt's `data/4x4x4_47_mod_2`.

How it was found: the class was reached on the night of 2026-11-07 by restricting Kauers and Moosbauer's ⟨4×4×5:60⟩
scheme over F₂ to ⟨4×4×4⟩ and descending in the flip graph to rank 47.  Its symmetry orbit under GL(4,2)³ sandwiching
was then scanned with Boyar–Peralta-style heuristic programs for each side, the C side through
its transpose.  On 2026-11-08 an exact search over helper values settled the 283 best orbit points, which took one
side from 49 to 48.  Every orbit point the scan rated within 4 of its best was then
settled exactly, and none goes below 166; there is no lower bound for the whole orbit yet.

Also in PLinOpt as `data/4x4x4_47_mod_2_166` and `_166b`
([jgdumas/plinopt#39](https://github.com/jgdumas/plinopt/pull/39), merged 2026-11-10).

### 4x4x4_47_mod_2_167: 167 XORs over F₂

44 + 49 + 74 = 167 XORs, in the class of Kauers and Moosbauer's rank-47 scheme.  Found 2026-10-17 by simulated
annealing over the class's orbit, with moves by elementary matrices scored by Boyar–Peralta, and an exact helper
search that took the expensive side from 50 to 49.  It was the record until the 166.  Also in PLinOpt as
`data/4x4x4_47_mod_2_167` ([jgdumas/plinopt#22](https://github.com/jgdumas/plinopt/pull/22), merged 2026-10-19),
where J.-G. Dumas later compacted the A-side program; the files here are the ones we submitted.

### The schemes of large/: checking and reproducing

`tools/kronexact` (Rust; `rayon` and `serde_json` only) is the certificate for the schemes of `large/`.

- **`check SCHEME.json.gz`** clears the common denominator of each of the three factors and evaluates every Brent
  equation in 128-bit integers, after proving from the largest entries that no partial sum can overflow.  For
  ⟨31×32×32⟩ that is about 10⁹ equations.  It then changes one coefficient and requires the check to fail.  The
  check does not depend on how a scheme was found.
- **`replay SOURCE PATH OUT`** redoes one deletion and its reductions over ℚ: the dependencies among the Kronecker
  products are computed modulo three primes just below 2⁶¹, lifted to rationals from two of them and compared with
  the third, and the fold is done in exact rational arithmetic.  The result is then checked as above.
- **`tools/check_json.py`** is a second opinion from other code: it multiplies random matrices modulo four primes.

We gated `kronexact` before using it: on the ⟨15×16×16:2200⟩ scheme it reproduces, entry for entry, the scheme that
the earlier Python pipeline had verified by two other routes, and it rejects a scheme with a product removed.

To reproduce a scheme from LITA's files: download `schemes/kxkxk_rR.npz` from
[khoruzhii/lita](https://github.com/khoruzhii/lita) (commit 472a79f), convert it with
`python3 tools/lita_npz2json.py IN.npz kxkxk_mR_Q.json`, then run `kronexact replay` with `path_1.json`,
`path_2.json`, … in turn, each on the output of the one before.  The paths were found by a search modulo one
20-bit prime over which index to delete and which products to drop; that search program is not in this repository.

One deletion takes far more off an odd square's rank than off an even one's: 153 at k = 17 rising to 527 at k = 31,
against 38 at k = 18 rising to 66 at k = 32.  Further deletions keep paying: every format we reached from
k = 18 or k = 20 is reached at a lower rank from the odd square above it, so no scheme in the list starts from those
two.  The largest relative gain is 7.7% (⟨17×19×19⟩, 3354 against 3633).  The squares themselves do not reduce (we
tried k = 17, 18 and 19).

### The schemes of products/: shared-factor products

**The product.**  Take a base scheme for ⟨a×b×c⟩ with r products and a second format ⟨p×q×s⟩, the block sizes: every
entry of A becomes a p×q block, every entry of B a q×s block, every entry of C a p×s block, and the result is a scheme
for ⟨ap×bq×cs⟩.  The plain Kronecker product replaces each base product by a scheme of ⟨p×q×s⟩ and has rank
r · R(p,q,s).  If g of the base products have the same factor on B up to a scalar, then after blocking that factor
is one q×s block matrix Y and the g other factors are p×q blocks X₁, …, X_g, and the g block products X₁·Y, …, X_g·Y
are one product: the X's stacked into a gp×q matrix, times Y.  So the group can be replaced by one scheme of
⟨gp×q×s⟩, at R(gp,q,s) instead of g · R(p,q,s).  A shared factor on A gives ⟨p×q×gs⟩ in the same way (the other
factors side by side), and one on C gives ⟨p×gq×s⟩.  That is the serendipitous product of Section 2.5 of Perminov's
paper, which attributes it to Smith and its general form to Sedoglavic (a scheme written as a sum of blocks, each
block replaced by a scheme of the block's format times the second format).  The paper applies it across the catalog;
the groups of base products sharing a factor are its "buds", a term it credits to Sedoglavic.

Example 1: ⟨11×4×3:104⟩ with block sizes ⟨1×3×6⟩ gives ⟨11×12×18⟩.  The plain Kronecker product turns each of the 104
base products into a row vector times a 3×6 matrix, 18 multiplications: 104 · 18 = 1872.  The 104 base products fall
into 30 groups that share their factor on B:

| Groups | Products in each | Replaced by | Cost |
|---|---|---|---|
| 15 | 4 | ⟨4×3×6:54⟩ | 810 |
| 14 | 3 | ⟨3×3×6:40⟩ | 560 |
| 1 | 2 | ⟨2×3×6:30⟩ | 30 |

That is 1400 for ⟨11×12×18⟩, where the table has 1476.

Example 2: the catalog's ⟨3×3×9:63⟩ has 27 pairs of products that share a factor.  With block sizes ⟨3×3×3⟩,
each pair is replaced by a scheme of ⟨3×3×6⟩ of rank 40 and each of the other 9 products by ⟨3×3×3:23⟩:
27 · 40 + 9 · 23 = 1287 for ⟨9×9×27⟩, where the table has 1343 and the plain product has 63 · 23 = 1449.

Both ranks, 1400 and 1287, were already in Perminov's list of serendipitous-product ranks for formats up to 32 (see
[the update of 2026-11-28](#update-of-2026-11-28)), with the same constructions, so neither scheme is kept here.

**What we did.**  Perminov's paper reports ranks; many of them need a scheme for every format that appears in a
replacement, and those in turn may be sub-formats, direct sums or products of other schemes.

1. *A screen that only uses what can be built.*  Every rank in a plan is the rank of a scheme we hold as a file, or
   of one that sub-format, direct sum or Kronecker product gives from such files.  The bar a plan has to beat is
   Sedoglavic's table closed under the same three operations.
2. *A builder.*  `kronexact build` executes a plan down to its files and writes the scheme.
3. *An exact check* of every result, as for `large/`, and a second check by other code (random matrices modulo four
   primes).

864 schemes were built this way; 683 were listed until 2026-11-28, 4 now (the others matched or trailed a rank
published before we found them).  The rank-40 scheme of ⟨3×3×6⟩ is a replacing block in 1 of the listed ones;
the catalog's JSON files do not have it (they have rank 42).  It is Smirnov's scheme in the
accurate form of Dumas, Pernet and Sedoglavic, PLinOpt's `data/3x3x6_40_DPS-accurate`, here as
[products/base/3x3x6_m40_DPS-accurate.json](products/base/3x3x6_m40_DPS-accurate.json).

**Blocks with two dimensions.**  Products that share factors in two slots form a grid, an image of ⟨1×q×r⟩ (Section
2.6.4 of Perminov's paper).  4 of the listed schemes use one.  4 use a variant in which the factors of four
products lie in a plane in each of two slots without being proportional; their sum is still an image of ⟨1×2×2⟩.
Where we built the same format with and without them, either gained 1 to 12 products.

**Deletions.**  The product schemes do not 2-reduce as they stand (we tried the 40 of lowest rank).  After deleting
one index they do.  We searched every product scheme of rank up to 4000, deleting the first and the last index of
each slot: 628 results below the table, all certified, of which the best per format that is not implied by other
schemes is listed (227 until 2026-11-28, 185 now, with the five from ⟨9×18×18:1600⟩ below).  Product schemes above rank 4000 were not searched.

**Exponent.**  We also tried ⟨3×3×6:40⟩ for a better exponent.  No rank-40 scheme we hold has two products sharing a
factor, the ⟨9×18×18:1600⟩ products do not 2-reduce, and every deletion moves the exponent away from 2.7743.  The
five deletions listed above are what that attempt left.

**To reproduce.**  The plans name the catalog's files by their paths in
[Perminov's catalog](https://github.com/dronperminov/FastMatrixMultiplication) at commit f70078c, so a checkout of
that commit is needed; the other files they name are in this repository.  Every scheme file is, byte for byte, the
compressed output of one command run in its folder, and `certificate.log` is what that command printed:

```sh
cargo build --release --manifest-path tools/kronexact/Cargo.toml
KX=$PWD/tools/kronexact/target/release/kronexact
cd products/10x21x26_3266_integer                  # a product
$KX build plan.json out.json --catalog /path/to/FastMatrixMultiplication
gunzip -c 10x21x26_m3266.json.gz | cmp - out.json
cd ../9x17x17_1542_dyadic                # a deletion: builds the product scheme, then replays the path
$KX replay source_plan.json path_1.json out.json --catalog /path/to/FastMatrixMultiplication
gunzip -c 9x17x17_m1542.json.gz | cmp - out.json
```

Both commands end with the exact check of what they wrote.

### The rectangular schemes: projection and 2-reduction

Twelve of the twenty-two start from the square schemes of Khoruzhii, Serafin, Gelß and Pokutta, *Local Improvements
to Trilinear Aggregation* ([khoruzhii/lita](https://github.com/khoruzhii/lita)), as included in Perminov's catalog.
Nine start from other schemes of that catalog, and one is a direct 2-reduction of a ternary catalog scheme by
MerlijnW70 ([MerlijnW70/fmm-schemes](https://github.com/MerlijnW70/fmm-schemes)).  The steps:

1. **Project.** Delete one index: a row of A, a column of B, or an inner index (a column of A together with the
   matching row of B).  This gives a scheme for the next smaller format; products with a factor that becomes zero
   disappear.
2. **Reduce.** In the projected scheme the Kronecker products of two of the three factors of the products become
   linearly dependent; the scheme is *2-reducible* in LITA's sense.  Each dependency lets one product's third factor
   be folded into the others, which removes that product.
3. **Choose what to remove.** Which products the dependencies remove is a search.  An exchange search over pivot sets
   picks them so that many more products vanish than there are dependencies: 14 dependencies remove 30 products for
   13×14×14 at rank 1564, and 17 remove 113 for 14×15×15.

The pivot search runs modulo the prime 1048573.  The reduction is then replayed exactly over ℚ, with the
dependencies lifted from several primes.  The result is verified against the Brent equations by two independent
routes, and a copy with one coefficient changed must be rejected.  Finally an independent program runs it on random
integer matrices.  The method is LITA's, and Perminov's catalog already holds projected LITA schemes; our part is the
choice of which products to remove.

**The sweep of 2026-11-20.**  The pivot search was rewritten in Rust, about ten times faster per core, and run over
every scheme file of the catalog at commit f70078c that it could read: 2,625 files, each reduced directly and after
every single-index deletion in each of the three positions, 72,826 runs.  Every result below both the table and the
catalog was replayed exactly and verified as above.  The verified schemes were then used as sources themselves,
round after round, until a round gave nothing new.  What it showed:

- Which index is deleted matters, and so does its position.  From LITA's ⟨16×16×16:2236⟩ the best row deletion gives
  2202, and inner index 9 gives 2200.
- Reducing a catalog scheme without deleting anything gave no record.
- Schemes found this way are good sources.  LITA's ⟨15×15×15:1977⟩ alone leads to seven of the schemes here, each
  from an earlier one by one more deletion: 14×15×15, 14×14×15, 13×15×15, 13×14×15, 13×14×14, 13×13×15 and 13×13×14.
  The family ends there in our runs: one more deletion reaches ⟨13×13×13⟩ at 1417 at best, where LITA's own square
  has 1379, and the formats with a 12 come out 44 or more above the tables.
- More search per reduction (5 times the idle budget and 16 times the restarts) found nothing that the standard
  setting does not find.

How each scheme was derived.  "Products left" is the count after the deletion and before the reduction; a + b in
the next two columns means successive reductions along different factors.  Indices count from 0 and refer to the
source in the ordering in which it was found, which for the four reordered schemes is not the ordering stored here;
the path files in [checks/discovery](checks/discovery) give every step as it was run.

| Scheme | Source | Deleted | Products left | Dependencies | Products removed | Rank | Found |
|---|---|---|---|---|---|---|---|
| 4x11x13_397 | catalog ⟨4×12×13:423⟩, ternary | inner index 0 | 418 | 17 | 21 | 397 | 2026-11-20 |
| 4x11x14_426 | catalog ⟨4×12×14:455⟩, ternary | inner index 3 | 443 | 16 | 17 | 426 | 2026-11-20 |
| 4x11x16_477 | catalog ⟨4×12×16:513⟩, ternary | inner index 11 | 501 | 18 | 24 | 477 | 2026-11-20 |
| 4x13x14_498 | catalog ⟨4×13×15:520⟩ | column 2 of B | 520 | 17 | 22 | 498 | 2026-11-20 |
| 8x11x13_749 | catalog ⟨8×12×13:785⟩ | inner index 5 | 775 | 22 | 26 | 749 | 2026-11-20 |
| 9x11x11_705 | catalog ⟨9×11×12:738⟩ | column 7 of B | 728 | 20 | 23 | 705 | 2026-11-20 |
| 9x11x15_953 | catalog ⟨9×12×15:996⟩ | inner index 0 | 985 | 15 + 5 + 1 | 25 + 6 + 1 | 953 | 2026-11-20 |
| 9x11x16_987 | catalog ⟨9×12×16:1035⟩ | inner index 2 | 1012 | 11 + 6 | 19 + 6 | 987 | 2026-11-20 |
| 11x13x16_1444 | catalog ⟨12×13×16:1509⟩ | row 1 of A | 1479 | 19 + 11 + 2 | 22 + 11 + 2 | 1444 | 2026-11-20 |
| 12x13x13_1275 | LITA ⟨13×13×13:1379⟩ | row 0 of A | 1360 | 15 | 85 | 1275 | 2026-11-10, verified 2026-11-11 |
| 13x13x14_1477 | the 13x13x15_1577 scheme | inner index 0 | 1560 | 14 | 83 | 1477 | 2026-11-20 |
| 13x13x15_1577 | the 13x15x15_1762 scheme | column 10 of B, reduced to 1645, then column 2 of B | 1747, then 1610 | 19, then 14 + 6 | 102, then 27 + 6 | 1577 | 2026-11-20 |
| 13x14x14_1538 | the 13x14x15_1645 scheme | inner index 0 | 1628 | 15 | 90 | 1538 | 2026-11-20 |
| 13x14x14_1564 | LITA ⟨14×14×14:1594⟩ | row 7 of A | 1594 | 14 | 30 | 1564 | 2026-11-10, verified 2026-11-11 |
| 13x14x15_1645 | the 13x15x15_1762 scheme | column 0 of B | 1742 | 14 | 97 | 1645 | 2026-11-20 |
| 13x14x16_1805 | MerlijnW70's ⟨13×14×16:1806⟩, ternary | none | 1806 | 1 | 1 | 1805 | 2026-11-10 |
| 13x15x15_1762 | LITA ⟨15×15×15:1977⟩ | row 14 of A, reduced to 1842, then row 6 of A | 1961, then 1791 | 23, then 16 | 119, then 29 | 1762 | 2026-11-20 |
| 13x15x15_1763 | the 14x15x15_1842 scheme | row 7 of A | 1797 | 21 | 34 | 1763 | 2026-11-10 |
| 14x14x15_1715 | the 14x15x15_1842 scheme | inner index 0 | 1827 | 17 | 112 | 1715 | 2026-11-10 |
| 14x15x15_1842 | LITA ⟨15×15×15:1977⟩ | row 0 of A | 1955 | 17 | 113 | 1842 | 2026-11-10 |
| 15x16x16_2200 | LITA ⟨16×16×16:2236⟩ | inner index 9 | 2236 | 16 + 1 | 34 + 2 | 2200 | 2026-11-20 |
| 15x16x16_2202 | LITA ⟨16×16×16:2237⟩ | row 9 of A | 2237 | 16 | 35 | 2202 | 2026-11-10, verified 2026-11-11 |

The catalog sources are in its `schemes/results`; the exact paths, the pivots and the verification logs of every
scheme are in [checks/discovery](checks/discovery).

Coefficients.  After each product is rescaled so that its A and B factors are primitive integer vectors, all
denominators sit on the C side, and an entry of C needs at most one division by a constant; the fourth column counts
the entries of C that need one.

| Scheme | Denominator primes | Largest denominator | Divisions after rescaling | Valid over F_p for |
|---|---|---|---|---|
| 4x11x14_426 | none (coefficients −2 to 2) | 1 | 0 | every p |
| 13x14x16_1805 | none (coefficients −1, 0, 1) | 1 | 0 | every p |
| 4x11x13_397 | 2 | 2 | 29 of the 52 entries of C | p ≠ 2 |
| 4x11x16_477 | 2 | 2 | 20 of 64 | p ≠ 2 |
| 4x13x14_498 | 2 | 8 | 56, one per entry of C | p ≠ 2 |
| 8x11x13_749 | 2 | 16 | 104, one per entry | p ≠ 2 |
| 9x11x11_705 | 2 | 8 | 99, one per entry | p ≠ 2 |
| 9x11x16_987 | 2 | 8 | 144, one per entry | p ≠ 2 |
| 11x13x16_1444 | 2 | 8 | 104 of 176 | p ≠ 2 |
| 9x11x15_953 | 2, 3 | 432 | 135, one per entry | p ≠ 2, 3 |
| 12x13x13_1275 | 2, 3, 13 | 117 | 156, one per entry | p ≠ 2, 3, 13 |
| 13x13x14_1477 | 2, 5, 17 | 1088 | 182, one per entry | p ≠ 2, 5, 17 |
| 13x13x15_1577 | 2, 5, 17 | 1088 | 195, one per entry | p ≠ 2, 5, 17 |
| 13x14x14_1538 | 2, 5, 17 | 1088 | 182, one per entry | p ≠ 2, 5, 17 |
| 13x14x14_1564 | 2, 5 | 200 | 182, one per entry | p ≠ 2, 5 |
| 13x14x15_1645 | 2, 5, 17 | 1088 | 195, one per entry | p ≠ 2, 5, 17 |
| 13x15x15_1762 | 2, 5, 17 | 1088 | 195, one per entry | p ≠ 2, 5, 17 |
| 13x15x15_1763 | 2, 5, 17 | 1088 | 195, one per entry | p ≠ 2, 5, 17 |
| 14x14x15_1715 | 2, 5, 17 | 1088 | 210, one per entry | p ≠ 2, 5, 17 |
| 14x15x15_1842 | 2, 5, 17 | 1088 | 210, one per entry | p ≠ 2, 5, 17 |
| 15x16x16_2200 | 2, 3, 5, 7 | 1440 | 240, one per entry | p ≠ 2, 3, 5, 7 |
| 15x16x16_2202 | 2, 3, 5 | 720 | 240, one per entry | p ≠ 2, 3, 5 |

Programs.  The programs of the fifteen schemes of 2026-11-20 are made by [tools/ring_slp.py](tools/ring_slp.py), a
greedy elimination of common pairs that only ever forms p·x + q·y with p and q coprime integers.  Every constant
of such a program is an integer or has a denominator that occurs in the scheme: the integer scheme's programs
contain no division, and those of the ℤ[1/2] schemes divide by powers of 2 only.  The C side is made from the
program of its transpose.  Counts are A side + B side + C side; the divisions and integer multiplications together
are the scalings.

| Scheme | Additions | Divisions (of which by a power of 2) | Integer multiplications | Total |
|---|---|---|---|---|
| 4x11x13_397 | 482 + 1,244 + 876 = 2,602 | 25 (25) | 47 | 2,674 |
| 4x11x14_426 | 472 + 1,194 + 989 = 2,655 | 0 | 10 | 2,665 |
| 4x11x16_477 | 489 + 1,134 + 1,079 = 2,702 | 3 (3) | 3 | 2,708 |
| 4x13x14_498 | 1,356 + 5,041 + 1,234 = 7,631 | 2,002 (2,002) | 2,259 | 11,892 |
| 8x11x13_749 | 1,863 + 2,935 + 2,704 = 7,502 | 759 (759) | 847 | 9,108 |
| 9x11x11_705 | 1,339 + 3,533 + 2,475 = 7,347 | 1,172 (1,172) | 1,502 | 10,021 |
| 9x11x15_953 | 1,726 + 4,010 + 4,318 = 10,054 | 1,713 (1,472) | 1,690 | 13,457 |
| 9x11x16_987 | 1,755 + 3,462 + 4,768 = 9,985 | 2,091 (2,091) | 1,716 | 13,792 |
| 11x13x16_1444 | 2,775 + 3,157 + 4,056 = 9,988 | 345 (345) | 112 | 10,445 |
| 13x13x14_1477 | 4,192 + 4,420 + 5,863 = 14,475 | 3,024 (1,188) | 2,207 | 19,706 |
| 13x13x15_1577 | 4,271 + 4,890 + 5,557 = 14,718 | 2,861 (1,123) | 2,183 | 19,762 |
| 13x14x14_1538 | 4,467 + 4,604 + 6,007 = 15,078 | 3,071 (1,204) | 2,376 | 20,525 |
| 13x14x15_1645 | 4,666 + 4,556 + 6,456 = 15,678 | 3,260 (1,377) | 2,334 | 21,272 |
| 13x15x15_1762 | 5,044 + 5,100 + 5,892 = 16,036 | 3,119 (1,306) | 2,305 | 21,460 |
| 15x16x16_2200 | 14,074 + 13,892 + 15,364 = 43,330 | 9,661 (4,319) | 12,812 | 65,803 |

The programs of the seven schemes of 2026-11-10 and 11 come from one randomized loop of PLinOpt's `optimizer -O 1`.
They are correct over ℚ, but apart from the ternary one they also divide by constants the scheme itself does not
need, so over another ring use the matrices, or make new programs with `python3 tools/ring_slp.py PREFIX`.

| Scheme | Additions | Divisions (of which by a power of 2) | Integer multiplications | Total |
|---|---|---|---|---|
| 12x13x13_1275 | 12,287 | 2,160 (1,735) | 984 | 15,431 |
| 13x14x14_1564 | 32,015 | 11,422 (1,223) | 1,523 | 44,960 |
| 13x14x16_1805 | 10,903 | 0 | 0 | 10,903 |
| 13x15x15_1763 | 16,335 | 2,495 (694) | 1,171 | 20,001 |
| 14x14x15_1715 | 16,825 | 2,680 (792) | 1,210 | 20,715 |
| 14x15x15_1842 | 17,598 | 2,741 (845) | 1,192 | 21,531 |
| 15x16x16_2202 | 43,925 | 13,636 (2,368) | 2,063 | 59,624 |

Both sets of counts are upper bounds that more optimization would lower.

Five of the earlier schemes (13x14x14_1564, 13x15x15_1763, 14x14x15_1715, 14x15x15_1842 and 15x16x16_2202) are in
PLinOpt's `data/` through [jgdumas/plinopt#40](https://github.com/jgdumas/plinopt/pull/40), merged 2026-11-13, and
the first four are in Perminov's catalog since its commit f70078c.  The schemes of 2026-11-20 are, for now, only
here.

## Credits

- Khoruzhii, Serafin, Gelß and Pokutta ([LITA](https://github.com/khoruzhii/lita)): the square schemes behind twelve
  of the rectangular ones, every scheme of `large/` and 79 of `oblique/`, and 2-reducibility, the reduction all of
  them use.
- Haotian He ([heht24-cyber/fmm-oblique-records](https://github.com/heht24-cyber/fmm-oblique-records)): the oblique
  deletion, deleting along a general direction instead of a single index, which every scheme of `oblique/` is found
  with; and 10 of his schemes, parts of 16 schemes of `constructions/`.
- Andrew Perminov's [catalog](https://github.com/dronperminov/FastMatrixMultiplication), where we found LITA's and
  MerlijnW70's schemes and the nine schemes that nine of the records of 2026-11-20 start from; the base schemes
  of all but five of the schemes of `products/`, most of the small factors of the Kronecker products behind 100 schemes
  of `oblique/` (the others are Smirnov's ⟨3×3×6:40⟩ below and PLinOpt's `4x4x4_48_201` and `3x4x7_63_rational`), and parts of 68 schemes of `constructions/`; his paper [arXiv:2606.02480](https://arxiv.org/abs/2606.02480), whose
  shared-factor product those schemes are built with; and his 58-addition scheme cn122, the start of the 55.
- Alexandre Sedoglavic's table at [fmm.univ-lille.fr](https://fmm.univ-lille.fr/) and
  [sedoglavic/fmm_digest](https://github.com/sedoglavic/fmm_digest), and the general form of the serendipitous
  product, which Perminov's paper attributes to him; and 100 of the schemes posted with his table, parts of 145
  schemes of `constructions/`.
- Warren D. Smith, to whose report *Fast matrix multiplication formulae* (technical report, 2002) Perminov's
  paper attributes the serendipitous product.  We have not found a copy of the report and rely on that paper's
  account of it.
- Smirnov's ⟨3×3×6:40⟩, in Dumas, Pernet and Sedoglavic's accurate form (PLinOpt's `data/3x3x6_40_DPS-accurate`),
  the replacing block in 1 of the listed product schemes.
- Heule, Kauers and Seidl's database of rank-23 3×3 schemes; Yinqi Sun's chain covering; Karstadt and Schwartz's
  alternative-basis model; Nielsen's 52; Stapleton and Perminov's 51.
- Dumas, Pernet and Sedoglavic for the rational rank-48 class, made from AlphaEvolve's complex scheme, and Li, Wang
  and Hu for the curve it lies on; Ruchit Patel for the value-set search.
- Kauers and Moosbauer for flip graphs, their ⟨4×4×5:60⟩ scheme and their rank-47 class.
- Jean-Guillaume Dumas and the PLinOpt authors for the format and the checking and optimization tools.
- The searches, checks and write-ups were done with Claude Code (Anthropic).

## License

[Apache License 2.0](LICENSE).
