# ZBLL Algorithms

> Curated ZBLL (472) + PLL (21) algorithm sheet — 493 cases, 1,018 algorithms.

| Set | Description | Cases |
|-----|-------------|-------|
| **T** | Two adjacent corners need a U-perm swap | 6 |
| **U** | Corner cycle forming a U shape | 6 |
| **L** | Adjacent corner twist — L shape | 6 |
| **Pi** | Two twisted corners — Pi shape | 6 |
| **H** | Opposite corner swap — H shape | 4 |
| **Sune** | Three corners twisted — Sune | 6 |
| **As** | Three corners twisted — Anti-Sune | 6 |

AUF hints (e.g. `[U]`, `[U']`, `[U2]`) are embedded at the start of each algorithm where applicable.

---

## Set T

*Two adjacent corners need a U-perm swap*

### T1: 2GLL

#### Subcase 1

- R U R' U R U2 R' U2 R' U' R U' R' U2 R
- [U'] R U R' U' R' F D' R U R' D R2 U' R' F'
- [U2] L' U' L U' L' U2 (L R) U R' U R U2 R'

#### Subcase 2

- [U] R' U R U2 R' U' R U' R U R' U' R' U' R U R U' R'
- [U] x D' R' U R D R2' D2 R U' R' D2 (R l)
- [U'] x' D R U' R' D' R2 D2 R' U R D2 (R' l')
- R U R' U R U' R2 U' R' U' R U R' U' R2 U2 R
- [U] R' U2 R2 U R2' U R2 U2 R' L' U' L U' L' U2 L

#### Subcase 3

- [U] R U2 R' U' R U' R2 U2 R U R' U R

#### Subcase 4

- [U'] R' U2 R U R' U R2 U2 R' U' R U' R'
- [U] L' U2 L U L' U L2 U2 L' U' L U' L'

#### Subcase 5

- R U R' U R U2 R' U' R U2 R' U' R U' R'
- [U] R' U R U2 R' U' R U2 R' U' R U' R' U R

#### Subcase 6

- [U'] R U' R' U2 R U R' U2 R U R' U R U' R'

#### Subcase 7

- [U] R U2 R' U' R U' R' U R U R' U R U2 R'

#### Subcase 8

- [U'] R' U2 R U R' U R U' R' U' R U' R' U2 R
- [U] L' U2 L U L' U L U' L' U' L U' L' U2 L

#### Subcase 9

- R U R' U R U' R' U R' U' R2 U' R2' U2 R

#### Subcase 10

- R' U' R U' R' U R U' R U R2' U R2 U2 R'
- [U2] L' U' L U' L' U L U' L U L2' U L2 U2 L'
- [U] R' U R2 U R' U R' U' R U' R' U' R U R U' R'

#### Subcase 11

- R U R2 U' R2 U' R2 U2 R U' R U' R'

#### Subcase 12

- R' U' R2 U R2 U R2 U2 R' U R' U R

### T2: Diag

#### Subcase 1

- [U'] R U' R2' D' r U2 r' D R2 U R'

#### Subcase 2

- [U] R' U R2 D r' U2 r D' R2' U' R
- [U'] R' U' R U' R' U R U R' F' R U R' U' R' F R2

#### Subcase 3

- [U'] R U R' F' R U R' U' R' F R U' R' F R U R U' R' F'
- [U2] R U R' U R U R2' D' r U2 r' D R2 U R'

#### Subcase 4

- [U'] R U2 R' U2 R U R2' D' R U' R' D R U2 R U' R'
- [U2] R U' R2' D' r U2 r' D R2 U' R' U' R U' R'

#### Subcase 5

- [U'] R U R' U2 R' D' R U R' D R2 U' R' U R U' R'
- [U] R2 U R' D' R U R' D R' U' R2 U' R2'

#### Subcase 6

- [U] R' U' R U2 R D R' U' R D' R2 U R U' R' U R

#### Subcase 7

- [U2] R U R' U' R U R2 D' R U' R' D R U2 R U' R'
- R2' U' R U F' U2 R' U2 R F U' R

#### Subcase 8

- [U2] R' U' R U R' U' R2 D R' U R D' R' U2 R' U R
- [U] R2' D' R U' R' D R2 U' R' U R' D' R U R' D R2

#### Subcase 9

- [U'] z D' R2 D R' U' R D' R' U2 R' D R U' (z')
- [U] M' U R U' r' U' R U R' r' D' r U r' D r
- [U'] F R' D' R U R' D R U R' D' R U' R' D R U' F'
- [U] r' F R F' r U' R D R' U' R D' R' U' R'

#### Subcase 10

- [U] R' F' R U R' U2 R' D R U2 R' D' R U' R' F R U R
- R' U2 R' D' R2 U' r' F R' F' r U' R' D R2
- [U2] r U r' R U R' U' R U R' U' r U' r' F R U R' U' F'
- [U] f' U' F R' D' R U2 R' D R U' f R' F' R

#### Subcase 11

- [U'] R (U' D) R' U2 R D' R U R' U2 R U R2'
- R2' U R U2 R' U R D' R U2 R' D U' R
- [U2] R2' F R U R U' R' F R U2 R' U2 R' F2 R2

#### Subcase 12

- [U] R U' R' U R U R' U' R U R' U R' D' R U R' D R
- [U] R' U R U2 R' D R' U' R U2 R' U' R D' R
- [U] R' (U D') R U2 R' D R' U' R U2 R' U' R2
- [U] F U' R2 U R' U R U2 R2' U' R U2 R' F'

### T3: Same/Opposite

#### Subcase 1

- [U'] R U' R' U2 L R U' R' U L'
- [U] R' U2 R U R2 F R U R U' R' F' R

#### Subcase 2

- [U] R' U R U2 r' R' F R F' r
- [U'] r' F R' F' r R U2 R' U' R

#### Subcase 3

- [U'] R' U' R2 U R' F' R U R' U' R' F R2 U' R' U' R' U R
- [U] F' R U R' U R' D' R U' R' D R U' R' F R2 U' R' U' R U R'
- [U'] R' F R' F' R2 U' f U' R' U S' R U R' F'

#### Subcase 4

- [U'] r U' r U2 R' F R U2 r2 F

#### Subcase 5

- [U'] R' U' R U' R' U2 R' D' R U' R' D R U R
- R' U' R' D' R U R' D R U2 R U R' U R
- [U2] R' F R' F' R2 U' R' U' F' U' F R
- [U] R U2 R' U' R' F R2 U' R' U' R U R' F' R U' R'

#### Subcase 6

- R U R D R' U' R D' R' U2 R' U' R U' R'
- [U] R U R' U R U2 R D R' U R D' R' U' R'
- [U2] R U R2' F R F' R U' R' F' U F

#### Subcase 7

- [U] F U' R' U2 R U F' R' U' R U R' U R
- [U'] R' D' R U R' D R U R U' R' U R U' R' U' R U R'

#### Subcase 8

- [U] R D R' U' R D' R' U' R' U R U' R' U R U R' U' R

#### Subcase 9

- [U] L' U' L U' L' U L F U R U2 R' U' F'
- [U] R U' R' U R U R' U' R U R' U' R' D' R U' R' D R
- [U'] R' U' R U' R' U R F U' R' U2 R U F'

#### Subcase 10

- [U] R U R' U R U' R' U' R' F2 R F2 L' U2 L
- [U'] R' U R U' R' U' R U R' U' R U R D R' U R D' R'

#### Subcase 11

- [U] R' U2 R U R' U R F U R U2 R' U R U R' F'
- [U] R' F' R U' R' D R U2 R' (U' D') R' F R U R
- [U] r' U2 R U R' l' U2 R U R' U2 l U r
- [U'] L F R U2 R' U R U2 R' l' U R U2 r'

#### Subcase 12

- [U] r' U' l' U2 R U' R' U2 l R U' R' U2 r
- R U R' U R' D' R U R' D R U R' F R U R U' R' F'

### T4: Opposite/Same

#### Subcase 1

- [U'] F R U R' U' R U' R' U' R U R' F'

#### Subcase 2

- R U R' U2 R U' R' U2 R U' R2 F' R U R U' R' F
- [U] r U2 R2 F R F' U2 r' F R U R U' R' F'

#### Subcase 3

- l' U2 R' D2 R U2 R' D2 (R l)
- [U2] R' D U' R D R' U2 R D' R' D' U' R
- [U'] R U2 R' U2 R' F' R U2 R U2 R' F

#### Subcase 4

- l U2 R D2 R' U2 R D2 (R' l')
- [U2] R D' U R' D' R U2 R' D R D U R'
- [U] R' U2 R U' R' F R U R' U' R' F' R U' R

#### Subcase 5

- R U R2' D' R U2 R' D R U2 R U R' U' R U' R'
- [U] R' U2 R' D' R U2 R' D R3 U R' U R U2 R'
- [U] R' U2 R' D' R U2 R' D R' U R' U R U2 R'

#### Subcase 6

- [U] F R U R' U' F' R U R' U R U' R' U' R' F R F'
- [U'] R U2 R D R' U2 R D' R U' R U' R' U2 R
- R' U2 R U R' U R U' R' U2 R' D' R U2 R' D R2

#### Subcase 7

- [U2] R U R' U R' D' R U' R' D R U R U2 R'
- [U] R' D' R U R' D R U2 R U2 R' U R U R'

#### Subcase 8

- [U2] R' U' R U' R D R' U R D' R' U' R' U2 R
- [U2] R' U' R' D' R U R' D R U' R U' R' U2 R

#### Subcase 9

- [U'] R U' R2 D' R U' R' D R U' R U R' U R U R'
- [U'] R U2 R' U' R U' R2 F' r U R U' r' F

#### Subcase 10

- [U] r U2 R2' F R F' R U' R' U' r' F R F'
- [U2] f R' F' R U2' R' F R F' R U2' R' S'
- [U] R' U R2 D R' U R D' R' U R' U' R U' R' U' R
- [U] r U R' U' r' F R F' R' U2 R U R' U R

#### Subcase 11

- [U2] R' U' R U' F U' R' U R U F' R' U R

#### Subcase 12

- [U2] R U R' L' U2 R U' R' U2 L U R U' R'
- [U] R' D' R U R' D R2 U R' U2 R U' R' U' R U' R'

### T5: Adjacent/Same

#### Subcase 1

- r U R' U' r' F R F'
- [U] R U R D R' U' R D' R2
- [U'] x' D R U' R' D' R U R'

#### Subcase 2

- R U2 R' U2 R' F R U R U' R' F'
- L' U' L U r U r' U2 L' U2 L F'

#### Subcase 3

- [U'] R' U' R (U D') R U' R U R U' R2' D
- [U] R U R D R' U (R r') U2 r D' R2'

#### Subcase 4

- R' D' R U R' D R2 U' R' U R U R' U' R U R'
- [U] R' D R2 U' R' U R U R' U' R U R2 D' R

#### Subcase 5

- F' U' L' U2 L U' L' U' L F
- F' U' L' U2 L U F R U' R'
- [U'] R' U' R U' R' U R' F' R U R U' R' F R

#### Subcase 6

- R U R' U' R U' (R' L) U' R U R' L'
- R U R' U' R' F R f' R U R' S R U' R'
- R U S' R' U' R S R2 F R F'
- R U R' U' R' F R F' R' F R S R' F' R S'

#### Subcase 7

- [U2] R U R' U R U R' U2 L R U' R' U L'
- [U'] R' U' R U F U' R' U2 R U F' R' U2 R
- R U2 R (D' U) R U R' D R' U' R' U' R2
- F (R U R' U') R' F' R U2 R' U' R2 U' R' U R' U R

#### Subcase 8

- [U2] R2 U R3 U' R' U R' (U' D) U' R' U2 R D'
- R U2 R2' D R' U' R U D' R U' R2 U' R'
- [U] L U2 r' D' F r U' r' F' D r U' L'

#### Subcase 9

- [U] R' U' R U' R2' F' R U R U' R' F U R U' R' U2 R

#### Subcase 10

- [U'] r' F R F' r U' R' U' R U R' U' R U' R'
- [U'] M F R' F' r U R U R' U' R U' R'
- [U2] R' U' R U R' U' R2 D R' U2 R D' R' U R' U R
- [U2] F' U' L U L' F L U L' U' L U' L'

#### Subcase 11

- R U' R' U' R U R D R' U2 R D' R' U' R'

#### Subcase 12

- [U] M U' r U R' U' R' F R F' (R r') U M'
- [U'] F R U R' U' R' F' U2 R U R U' R2 U2 R

### T6: Adjacent/Opposite

#### Subcase 1

- F R F' r U R' U' r'
- [U'] R' U' R' D' R U R' D R2
- [U2] R' F' r U R U' r' F
- [U] R U2 R D R' U' R D' R' U' R'

#### Subcase 2

- [U2] R U R' U' R' F' R U2 R U2 R' F

#### Subcase 3

- [U] R U R' (U' D) R' U R' U' R' U R2 D'
- [U'] R' U' R' D' R U' M' U2 r' D R2
- [U'] R' U' R' D' R U' (R' r) U2 r' D R2

#### Subcase 4

- R D R' U' R D' R2' U R U' R' U' R U R' U' R
- [U] R U R' U' R' U' F R f' R' U R S
- [U'] F R2 D R' U' R D' R2 U' R U2 R' U' F'

#### Subcase 5

- [U2] F U R U2 R' U R U R' F'

#### Subcase 6

- [U] R U R' U' R U' R' U' F R U R' U' R' F' R
- R' U' R U R' U R r' F R' F' r R
- [U2] r' D' F' r U r' F r U r' F' D r
- R' B' U' R U R' U R U R' U' B R

#### Subcase 7

- R' U2 R' (U' D) R' U' R D' R U R U R2'
- [U2] R' U' R U' R' U' R U2 r' R' F R F' r
- [U] R U R' U' F' U' L' U2 L U F R U2 R'

#### Subcase 8

- [U] R' U2 R F U' R' U R U F' R' U R

#### Subcase 9

- [U2] F R U R' U' R U R' U' F' R U R' U' R' F R F'
- R U2 R' U2 R U' R' U r' F R F' r U' R'

#### Subcase 10

- F U R' U' R F' R' U' R U R' U R
- [U2] R U R' U' R U R2 D' R U2 R' D R U' R U' R'

#### Subcase 11

- R' U R U R' U' R' D' R U2 R' D R U R

#### Subcase 12

- [U] R' U2 R U' R' D R' U R U R' U2 R U' D' R
- [U] R' (U2 D') R U' R' D R' U R U R' U2 R U' R
- [U2] R' U2 R2 U R' U' R' U2 F' R U2 R U2 R' F

---

## Set U

*Corner cycle forming a U shape*

### U1: 2GLL

#### Subcase 1

- [U] R' F' R U R' U' R' F D' R U R' D R2
- [U] R U2 R' U' R U' R' U2 R' U2 R U R' U R
- [U] R U2 R' U' R U' (R' r') F2 r U r' F r

#### Subcase 2

- [U2] (l' R') D2 R U R' D2 R2 D' R' U' R D
- (l R) D2 R' U' R D2 R2' D R U R' D'
- [U2] R' U' R U R U' R' U' R' U R U' R U' R' U2 R U R'
- R U R' U' R U' R U2 R2 U' R U R' U' R2 U' R2

#### Subcase 3

- [U2] R U R' U R U2 R2 U' R U' R' U2 R
- L U L' U L U2 L2 U' L U' L' U2 L

#### Subcase 4

- R' U' R U' R' U2 R2 U R' U R U2 R'

#### Subcase 5

- [U'] R' U' R U R' U R U2 R' U R U2 R' U' R
- [U2] R U R' U R U2 R' U R U2 R' U' R U' R'

#### Subcase 6

- [U'] R U R' U' R U' R' U2 R U' R' U2 R U R'

#### Subcase 7

- [U] R U2 R' U' R U' R' U' R U R' U R U2 R'

#### Subcase 8

- [U] R' U2 R U R' U R U R' U' R U' R' U2 R
- [U'] L' U2 L U L' U L U L' U' L U' L' U2 L

#### Subcase 9

- [U] R U2 R2' U' R2 U' R' U R' U' R U R' U R

#### Subcase 10

- [U] R' U2 R2 U R2' U R U' R U R' U' R U' R'
- [U'] L' U2 L2 U L2' U L U' L U L' U' L U' L'
- [U2] R' U' R U R U' R' U' R U' R' U R' U R2 U R'

#### Subcase 11

- [U2] R U R' U R' U2 R2 U R2 U R2 U' R'
- [U2] R U R' U R' U' R U R U2 R' U2 R' U2 R

#### Subcase 12

- R' U' R U' R U R' U R U2 R' U2 R' U2 R
- R' U' R U' R U2 R2 U' R2 U' R2 U R

### U2: Diag

#### Subcase 1

- R U (R' L') U2 R U' R' U' R U' M' (x')
- S' R' U' R S R' U F' U' F U R

#### Subcase 2

- [U2] R' U' R U' F U' R' U R U R' U R U' F'
- [U2] L' R U R' U R U R' U2 L R U' R'
- L' U' (L R) U2 L' U L U L' U M'

#### Subcase 3

- R' U2 R U2 R' F' R U R' U' R' F R2
- R2 D' R U R' D R U R U' R' U' R

#### Subcase 4

- [U'] R' D' R U' R' D R2 U2 R' U R U R'
- [U2] R2 D R' U' R D' R' U' R' U R U R'

#### Subcase 5

- R U' R' U' R U R D R' U R D' R2'

#### Subcase 6

- [U2] R' U R U R' U' R' D' R U' R' D R2
- [U'] F U' R' U R U F' R' U2 R

#### Subcase 7

- [U'] r U2 R2 F R F' U2 r' R U R U' R'
- [U'] F R U R' U' f' R U R' S R U' R'
- [U] R U R' S' R U' R' f U R U' R' F'
- [U'] F R U R' U' F' R' F R S R' F' R S'

#### Subcase 8

- [U] R' U' R' F R f' R U R' S R U' R' U R
- [U'] R' U2 R F U' R' U R U R' U R U' F'
- [U'] R' U' F R' F' R2 S' R' U R S

#### Subcase 9

- [U] F U R U' R' F' R U R' U' M' U R U' r'
- R' F' U' F U F R S R' F' R S'

#### Subcase 10

- F U R U2 R' U R U R' U R U2 R' U R U R' F'
- F R U' R' U' R U2 R' U' R U' R' U' R U2 R' U' F'

#### Subcase 11

- [U'] R' U' F R' F' R U2 R S' R' U' R S
- [U] F R U R' U' F' R' F R2 B' R2' F' R2 B R'
- F U R U2 R2' U2 R U R' U R U2 R U R' F'

#### Subcase 12

- [U] S' R' U R S R' U2' R' F R F' U R
- [U] R B' R2' F R2 B R2' F' R F U R U' R' F'
- [U'] R U2 R2 D' R U' R' D R U' R' F R U R U' R' F'

### U3: Same/Same

#### Subcase 1

- R' F R U' R' U' R U R' F' R U R' U' R' F R F' R

#### Subcase 2

- [U'] F2 R U' R' U' R U R' F' R U R' U' R' F R F2'
- [U] R U R' U R U2 R2' F' R U R' U' R' F R2 U' R' U2 R

#### Subcase 3

- [U'] R2' F' R U R' U' R' F R2 U' R' U2 R2 U R' U R
- R U' R' U R U' L U r' F U2 R U2 R2
- [U'] S R U R' U' R' F R f' R' F R U R' U' F' U R
- [U'] R' U' F U R U' R' F' R f R' F' R U R U' R' S'

#### Subcase 4

- [U] R' U R U R' F' R U R' U' R' F R2 U' R' U2 R U' R' U2 R
- R' U2 R U R' U R U R' F' R U R' U' R' F R2 U' R' U2 R
- R' U2 F' R U R' U' R' F R2 F U' R' U' R U F'

#### Subcase 5

- (l R) U2 R' U2 R' F R F' r U' L' U R'
- [U] F U R' U' R F' U' R2 D' R U R' D R U R
- [U] R U' L U r' F R' F' R U2 R U2 (R' l')

#### Subcase 6

- (r' L') U2 L U2 r U' r' F R' F R F' r
- [U'] r' F R' F' R F' r U r' U2 L' U2 (r L)
- [U2] z U' D' R2' D R2 U R' D' R U' R U R' D

#### Subcase 7

- [U'] r U R' U' r' F R2 U' R' U' R U2 R' U' F'

#### Subcase 8

- R2' F R U R U' R' F' R U' R2' D' R U R' D R2
- [U] F U R U2 R' U R U2 R' U' R' F' R U2 R U2 R'

#### Subcase 9

- [U] F U R U2 R' U R U R2 F' r U R U' r'

#### Subcase 10

- [U'] F' U' r' F2 r U' r' F' r2 U R' U' r' F R
- [U'] R U2 R' U2 R' F R U R U2 R' U' R U2 R' U' F'

#### Subcase 11

- [U'] R' U' R F R2' D' R U R' D R2 U' F'
- [U2] l U R' D R U' (R' l') F' r U R U' r'

#### Subcase 12

- [U'] F U R2' D' R U' R' D R2 F' R' U R
- [U'] r U R' U' r' F (l R) U R' D' R U' R' (x)

### U4: Opposite/Opposite

#### Subcase 1

- F R U' R' U R U R' U R U' R' F'

#### Subcase 2

- [U] F' R U R' U' R' F R2 U R' U2 R U R' U2 R U' R'

#### Subcase 3

- [U2] (l' R') D2 R U2 R' D2 R U2 R
- R' U D R D R' U2 R D' R' U D' R
- [U] F' R U2 R' U2 R' F R U2 R U2 R'

#### Subcase 4

- (l R) D2 R' U2 R D2 R' U2 R'
- [U] R' U R' F R U R U' R' F' R U R' U2 R

#### Subcase 5

- R U R' U R U' R' U2 R' D' R U2 R' D R2 U' R'
- [U'] R U2 R' U' R U' R D' R U2 R' D R U2 R

#### Subcase 6

- [U'] R' U2 R U R' U R3 D R' U2 R D' R' U2 R'
- [U'] R' U2 R U R' U R' D R' U2 R D' R' U2 R'
- [U] R2 D' R U2 R' D R U2 R U R' U' R U' R' U2 R

#### Subcase 7

- R' U2 R U R' U R' D' R U' R' D R U R

#### Subcase 8

- R F U' R' U' R U2 R' U' R F' R'
- [U2] R U2 R' U' R' D' R U R' D R U' R U' R'

#### Subcase 9

- [U'] R U' R' U' R U' R' U R' D' R U R' D R2 U R'

#### Subcase 10

- [U'] R' U R U R' U R U' R D R' U' R D' R2 U' R
- [U] F R' F' r U R U R' F R' F' R2 U2 r'
- [U2] S R U2 R' F R' F' R U2 R' F R f'

#### Subcase 11

- R' U' R U2 R' F' R U R' U' R' F R2 U2 R' U R
- R' U' R F U' R' U' R U F' U R' U R

#### Subcase 12

- [U2] R U R' U R U R' U2 R U' R2 D' R U' R' D R
- [U2] R U R' U' L' U2 R U R' U2 L R U' R'

### U5: Adjacent/Same

#### Subcase 1

- R2 D' R U2 R' D R U2 R

#### Subcase 2

- R2 D' r U2 r' D R U2 R

#### Subcase 3

- [U] R' U' R2 D R' U' R D' R2' U2 R
- [U] R2' D' R U' R' D R2 U' R' U2 R

#### Subcase 4

- L U L' U L U2 L' r' F R F' r U R'
- [U2] R' U R U R' U2 R U R D R' U2 R D' R'

#### Subcase 5

- [U] R B R' U2 R B' R2 D2 r U' r' D2 R
- [U2] F R U R' U' R2 D R' U' R D' R2 U' R U R' F'
- [U2] F R U R2 D' R U' R' D R2 U' R' U' R U R' F'
- R U' R' D R' U' R D' R2 U R' U' R' U2 R'

#### Subcase 6

- [U'] R2' F' R U2 R U2 R' F U' R U R' U' R
- [U] R U r' F R' F' r U' R U R' U R U' R'

#### Subcase 7

- R D r' U2 r D' R' U2 R' U R U R' U R
- [U'] R' U R U R' U2 R (U' D') R U' R' U2 R U' R' D

#### Subcase 8

- R2' D' R U2 R' (U' D) R' U' R2 U R U R2'
- [U'] R2 D R' U R D' R2 U' R U' R' U2 R U' R' U2 R U R'
- [U] R U' R (U D) R' U R U2 R' U R D' R' U R'
- R2' U' S R2 S' R2 (U D') R U2 R' D R U2 R

#### Subcase 9

- [U] F U R U2 R' U R U2 R2 F R F' R U' R' F'
- R' F' r U2 R' D R U' R' D' R2 U' r' F

#### Subcase 10

- F U R U' R D R' U' R D' R2 U R U R' F'
- [U'] F R U R2 F R F' R' U2 R2 U R2 U R F'

#### Subcase 11

- [U'] R' U2 R' D' R U2 R' D R U2 R U R' U R
- R U' R' U' R U R' U R U R2 F' R U R U' R' F

#### Subcase 12

- [U'] R' U R U' R' U' R U2 R D R' U' R D' R2 U' R

### U6: Adjacent/Opposite

#### Subcase 1

- [U2] R2 D R' U2 R D' R' U2 R'
- l U' R' D R U2 R' D' R U' R'

#### Subcase 2

- [U2] R2 D r' U2 r D' R' U2 R'
- R' U2 R U R2 F' R U R U' R' F R
- R' U R U R' F' R U R' U' R' F R2 U' R' U' R

#### Subcase 3

- [U] R U R2' D' R U R' D R2 U2 R'
- [U] R2 D R' U R D' R2' U R U2 R'
- [U] R U R' U R U' R' U' R' F R U R U' R' F'

#### Subcase 4

- R U' R' U' R U2 R' U' R' D' R U2 R' D R
- [U2] r U' r' U' r U r' F R' F' R U R U2 R'

#### Subcase 5

- [U] R' F' R U2 R' F R2 D2 r' U r D2 R'
- R' U' R U R U R' U' R' U F R U R U' R' F'
- R U R2' D' r U2' r' D R2 U' R' U2' R U' R'

#### Subcase 6

- [U'] R U R' U R U' R' U F' R U2 R' U2 R' F R

#### Subcase 7

- [U2] F R' F' R U R U' R' U' R' U' R' F R F' U R
- [U2] R' D' r U2 r' D R U2 R U' R' U' R U' R'
- R U R' U' R U R2 D' R U R' D R2 U R' U' R U' R'

#### Subcase 8

- [U] R' U R' (U' D') R U' R' U2 R U' R' D R U' R
- [U2] R U2 R' U R U R2 D' r U2 r' D R2 U' R'

#### Subcase 9

- r U R' U R' D' R U R' D R U r' F R F'
- [U'] R U2 R2' D' R U2 R' D R2 U' R' U2 R U2 R'

#### Subcase 10

- [U] R U R' U R U' R' U R U' R' U' r' F R F' M'
- [U'] R' U' R U' R2 D' R U R' D F' R U R U' R' F R

#### Subcase 11

- [U'] R U2 R D R' U2 R D' R' U2 R' U' R U' R'
- [U] R' U' R U' R' U2 R2 U2 R D R' U2 R D' R2

#### Subcase 12

- [U'] R U' R' U R U R' U2 R' D' R U R' D R2 U R'

---

## Set L

*Adjacent corner twist — L shape*

### L1: 2GLL

#### Subcase 1

- [U'] R' U' R' F D' R U R' D R2 U' R' F' R
- [U2] R U R' U' r' F R F' R' F R F' r U R'
- [U'] R' U2 R U R U' R' U R' U R2 U' R' U' R U R'
- [U2] R U2 R' U2 R' U' R U R U' R' U2 R' U2 R

#### Subcase 2

- [U2] R U R' U R U' R' U R U' R' U R U2 R'
- [U2] R U2 R' U' R U R' U' R U R' U' R U' R'

#### Subcase 3

- R U2 R' U' R U' R' U2 R U R' U R U2 R'

#### Subcase 4

- R U R' U R U2 R' U2 R U2 R' U' R U' R'

#### Subcase 5

- R U R' U R U2 R' U R' U' R U' R' U2 R

#### Subcase 6

- R2 U' R U R U' R' U' R U' R' U R' U R2

#### Subcase 7

- [U'] R' U' R U' R' U2 R U' R U R' U R U2 R'
- [U] L' U' L U' L' U2 L U' L U L' U L U2 L'

#### Subcase 8

- [U'] R2 U R' U' R' U R U R' U R U' R U' R2
- [U] L2 U L' U' L' U L U L' U L U' L U' L2

#### Subcase 9

- R U2 R' U' R U' R' U R' U2 R U R' U R

#### Subcase 10

- [U2] R2 U R' U R' U' R U' R' U' R U R U' R2

#### Subcase 11

- [U'] R' U2 R U R' U R U' R U2 R' U' R U' R'
- [U] L' U2 L U L' U L U' L U2 L' U' L U' L'

#### Subcase 12

- [U] R2 U' R U' R U R' U R U R' U' R' U R2
- [U'] L2 U' L U' L U L' U L U L' U' L' U L2
- [U] R U R' U R U' R' U R U2 R2 U' R U' R' U2 R

### L2: Diag

#### Subcase 1

- F R U R2 F R F' R U' R' F'

#### Subcase 2

- R' (U' D) R' U' R D' R2 U R' U' R2' U2 R
- [U2] F R U' R' U' R U R D R' U' R D' R' U2 R' U' F'
- [U] R U R' U F' R U2 R' U' R' U' R' F R U R

#### Subcase 3

- r U2 R2 F R F' R U2 r'
- [U2] R' U' R U R' F' R U R' U' R' F R2

#### Subcase 4

- [U2] L' U2 R U' R' U2 L R U' R'
- r' U2' R U R2 F R F' U r
- [U'] r' U' F R' F' R2 U' R' U2 r
- [U] R U R' L' U2 R U R' U2 L

#### Subcase 5

- R' U R U' R' U' R U' R' U2 R' D' R U' R' D R2
- R' U R U' R' U' R U' R' U R2 D R' U' R D' R'
- [U'] R' U F' R U R' U' R' F R2 U' R' U' R U R' U' R

#### Subcase 6

- [U'] R U' R' U R U R' U R U' R2 D' R U R' D R
- [U2] R' U' R U R' U' R' F R2 U' R' U' R U R' F' U R

#### Subcase 7

- [U'] r U2 r2' R F R' F' r2 U2 r'
- [U'] L F2' L2' R U R' U' L2 F2' L'
- [U2] R' F2 R2 r' F' r U R2' F2 R

#### Subcase 8

- r U2 r2' F R F' R' r2 U2 r'

#### Subcase 9

- [U'] r U R2' D' R U2 R' D R U r' F R F'
- [U2] R' F' r U R' D R U R' D' R U' R U' r' F
- F R U R' U' F' r U r' U R U' M' U' r'

#### Subcase 10

- [U'] r U r' R U R' U' r U' r' F U R U' R' F'
- [U] F' r U R' U R' D R U' R' D' R U' r' F R
- [U2] F R' F' r U' R' D' R U2 R' D R2 U' r'

#### Subcase 11

- R U' R' U R U' R' U' R U R' U2 R' D' R U R' D R
- R D R' U R D' R' U2 R' U R U' R' U' R U R' U' R

#### Subcase 12

- [U'] R' D' R U' R' D R U2 R U' R' U R U R' U' R U R'

### L3: Opposite/Same

#### Subcase 1

- F R' F' r U R U' r'
- [U] R2 D R' U R D' R' U' R'
- [U'] l U' R' D R U R' D'

#### Subcase 2

- F R U R' U' R' F' R U2 R U2 R'

#### Subcase 3

- [U'] R2 U R' U' R' U R' D U' R' U R D'
- [U] R2 D r' U2 (r R') U' R D' R' U' R'
- [U2] F R U' R' U' R U R D R' U R D' R2 U' F'

#### Subcase 4

- R U' R' U R U' R' U' R U R2 D' R U' R' D R
- [U2] R' D' R U2 R' D R2 U' R' U R U' R' U' R U R'

#### Subcase 5

- [U2] R' F' R U R' U' R' F R U' R U R' U R
- [U'] F' L' U L U L' U2 L U F

#### Subcase 6

- [U'] L R U' R' U L' R U R' U R U' R'
- [U'] R F U' R' U R U R' U R U' F' R'

#### Subcase 7

- [U'] R' U2 R F U' R' U2 R U F' U' R' U R
- [U'] L U' R U R' L' U2 R U' R' U' R U' R'
- [U] L' U2 L F U R U2 R' U' F' U' L' U L

#### Subcase 8

- [U2] R' U2 R (U2 D') R U' R U R U' R2 D
- [U] L U r' D' F r U r' F' D r U2 L'
- [U] R U R2' U R' D U' R' U R D' R2 U2 R'

#### Subcase 9

- [U'] R' U2 R U R' U' F' R U R' U' R' F R2 U R' U R
- [U'] R' F R U R' U' F' R' F R F' R' F R F' U R
- [U'] R' U' R U' R' U R U' R' U R U' R2' D' R U2 R' D R2

#### Subcase 10

- [U'] R U R' U R U' R' U' r' F R F' M'
- [U'] R U R' U R U2 M' U R' U' r' F R F'
- [U] L U L' U L U' r' D' r U' r' F D

#### Subcase 11

- S U2 R' U2 R U2 F R f'
- R U R D R' U2 R D' R' U' R' U R U R'

#### Subcase 12

- [U'] R' U2 R2 U R' U' R' U2 F R U R U' R' F'
- [U] M U' M' F R' F' R U R U' r' U M'
- [U'] R' U' R' D' R U' R' U' D R' U' R2 U R U R2'

### L4: Opposite/Adjacent

#### Subcase 1

- [U] F' r U R' U' r' F R
- [U2] R2' D' R U' R' D R U R
- l' U R D' R' U' R D

#### Subcase 2

- [U2] R2' D' r U2 (r' R) U R' D R U R
- R2' U' R U R U' R (D' U) R U' R' D

#### Subcase 3

- [U'] R' U R U' R' U R U R' U' R2 D R' U R D' R'
- [U] F U R U2 R' U R2 D R' U R D' R2 F'
- [U] F U R U2 R' U R U R2' D' R U R' D R U' F'

#### Subcase 4

- [U] F' R U2 R' U2 R' F R U R U' R'

#### Subcase 5

- [U2] F R U' R' U' R U2 R' U' F'

#### Subcase 6

- [U2] R' F R U R U' R' F' U R U R' U R U' R'
- r' R' F R F' M' U' R U' R' U R
- [U2] r’ D’ F r U’ r’ F’ r U’ r’ F D r

#### Subcase 7

- r' F R' F' r R U2 R' U R U R' U R
- R U2 R' F' U' L' U2 L U F U R U' R'

#### Subcase 8

- R' U' R F U' R' U' R U F' R' U2 R

#### Subcase 9

- [U'] F R' F' R U R U' R' F U R U' R' U R U' R' F'
- R U R' U R U' R' U R U' R' U R2 D R' U2 R D' R2'

#### Subcase 10

- R' U' R U' R' U R F R' U R U' F'
- R U R' U R' D' R U2 R' D R2 U' R' U R U' R'

#### Subcase 11

- [U'] R' U' R' D' R U2 R' D R U R U' R' U' R

#### Subcase 12

- [U] F' R U2 R' U2 R' F U2 R U R U' R2 U2 R
- R' U R' U2 R U' R' U' R D' R U R' (U2 D) R

### L5: Same/Opposite

#### Subcase 1

- [U'] R' U2 R' D' R U2 R' D R2

#### Subcase 2

- [U'] R' U2 R' D' r U2 r' D R2
- [U2] r U r' U' L U r U' r2' F r U2 L'

#### Subcase 3

- [U2] R' U2 R U R2' D' R U R' D R2

#### Subcase 4

- R D R' U2 R D' R' U' R' U2 R U' R' U' R

#### Subcase 5

- [U'] R' D2 r U r' D2 R2 B R' U2 R B' R'
- R U2 R U R U' R2' D R' U R D' R U R'

#### Subcase 6

- [U'] R' U R U' R' U F' R U2 R' U2 R' F R2
- [U'] R U R' U' R U' R' U r' F R F' r U' R'

#### Subcase 7

- ‌[U2] R' U' R U' R' U' R U2 R D r' U2 r D' R'
- [U2] R U R' U' R' U' F U R U' R U' R' U R U R' F'
- [U'] D' R U R' U2 R U R' (U D) R' U2 R U' R' U' R

#### Subcase 8

- [U'] R' U2 R' D' R' F2 R2 U2 R2 F2 R D R2
- [U'] R2' D' R U2 R' D R U2 R' D' r U2 r' D R U2 R
- [U'] R' U2 R' D' R U2 R' (U' D) (F B') R2 (F' B) U' R2

#### Subcase 9

- [U'] R' U2 R U2 R' U' R2 D R' U2 R D' R2 U2 R
- [U] F' r U R2 D R U R' D' R U2 r' F R

#### Subcase 10

- [U2] F R U' R' U' R2 D R' U R D' R' U R' U' F'
- [U'] F R' U' R2 U' R2' U2 R F R' F' R2 U' R' F'

#### Subcase 11

- F' R U R' U' R' F R2 U' R' U' R U' R' U R U R'
- [U2] R' U' R U' R' U2 R' D' R U2 R' D R U2 R

#### Subcase 12

- [U'] R' U R2 D R' U R D' R' U2 R' U R U R' U' R
- [U'] R' U R U' R' U R U R' U' R U' R D R' U2 R D' R'

### L6: Same/Adjacent

#### Subcase 1

- R U2 R D R' U2 R D' R2
- [U2] l U R' D R U2 R' D' R U R'

#### Subcase 2

- [U'] R' F' R U R' U' R' F R2 U' R' U2 R
- R U2 R D r' U2 r D' R2

#### Subcase 3

- [U] R U2 R' U' R2 D R' U' R D' R2'
- [U] R U R' U' R U R2' D' R U R' D R2 U' R'
- [U] R U2 R2' D' R U' R' D R2 U' R'

#### Subcase 4

- [U'] R' D' R U2 R' D R U R U2 R' U R U R'
- [U] r' F R F' r U R2 U2 R U R' U R
- [U2] R U2 R' U' R' F R F' r U' r' U r U r'

#### Subcase 5

- R D2 r' U' r D2 R2 F' R U2 R' F R
- R U R' U2 R U R2' D' r U2 r' D R2 U' R'

#### Subcase 6

- [U] R' F' R U2 R U2 R' F U' R U R' U' R U' R'

#### Subcase 7

- [U] R U R' U R U R' U2 R' D' r U2 r' D R
- [U] R U R' U R U' R2 D' R U' R' D R2 U' R' U R U' R'
- R' U' R U2 R' U' R (U' D') R U2 R' U R U R' D

#### Subcase 8

- R' U R' D' R U R' U2 R U R' (U D) R U' R
- [U'] F2 U' F R2 u R' U R U' R u' R2' F

#### Subcase 9

- R U2 R' U2 R U R2 D' R U2 R' D R2 U2 R'
- F R' F' r U' R' D' R U' R' D R U' R U' r'

#### Subcase 10

- [U2] R' F' R U R' U' R' F D' R U' R' D R2 U R' U R
- [U] r' R F R' F' r U R U R' U' R U R' U' R U' R'

#### Subcase 11

- [U] R U R' U R U2 R D R' U2 R D' R' U2 R'

#### Subcase 12

- R U' R2' D' R U' R' D R U2 R U' R' U' R U R'

---

## Set Pi

*Two twisted corners — Pi shape*

### Pi1: 2GLL

#### Subcase 1

- R U R2 U' R2 U' R2 U2 R2 U' R' U R U2 R'
- [U'] R' U2 R U R' U' R2 U2 R2 U' R2 U' R2 U R
- F R U R' U' R U R' U' F' R U R' U' M' U R U' r'

#### Subcase 2

- [U] R U R' U R U2 R' U R U R' U R U2 R'
- [U'] R' U' R U' R' U2 R U' R' U' R U' R' U2 R

#### Subcase 3

- R' U2 R2 U R2' U R2 U2 R'
- [U2] L' U2 L2 U L2 U L2 U2 L'

#### Subcase 4

- R U2 R2' U' R2 U' R2' U2 R

#### Subcase 5

- [U] R U2 R' U' R U' R2 U' R U' R' U2 R
- [U'] R' U' R U' R' U2 R2 U2 R' U' R U' R'

#### Subcase 6

- [U] R U R' U R U2 R2 U2 R U R' U R
- [U'] R' U2 R U R' U R2 U R' U R U2 R'

#### Subcase 7

- R U R' U' R' U2 R U R' U R2 U2 R'
- [U2] F U R U' R' S U R U' R' f'
- f R U R' U' S' R U R' U' F'

#### Subcase 8

- R U R' U R U2 R' U' R U R' U R U2 R'

#### Subcase 9

- [U] R' U2 R U2 R' U R U2 R' U R U2 R' U' R
- [U2] R U R' U' R2 U R' U R U2 R2' U' R U R'

#### Subcase 10

- [U'] R U2 R' U2 R U' R' U2 R U' R' U2 R U R'
- [U2] R U R' U' R2 U R' U R' U' R U R U2 R2
- [U2] R U2 R' U2 R' F D' R U R' D R2 U' R' F'

#### Subcase 11

- [U2] R' U R U' R2 U2 R U R' U R2 U' R' U R
- [U2] R U' R' U2 R U R' U2 R U R' U2 R U2 R'
- R' U2 R2 U R2 U' R2 U2 R' S R2' S'

#### Subcase 12

- [U2] R2' U2 R U R U' R' U R' U R2 U' R' U R
- R U2 R2' U' R2 U R2' U2 R S R2 S'

### Pi2: Diag

#### Subcase 1

- [U] R' U' R' D' R U R' D R U2 R' D' R U2 R' D R2
- x' R' F2 R2 U' R' U R U' R' U R U' R' U R' F2 R

#### Subcase 2

- F U R' U' R2 U' R2' U2 R U2 R U R' F'
- F U R' U' R2 U' R2 U2 R F' L' U L
- [U2] R' F R U R' U' R' F' R2 F R' U R U' F'

#### Subcase 3

- F R2' U' R U' R U' R' U2 R' U R2 F'
- R F U' R2' U' R U' R' U2' R2 U F' R'

#### Subcase 4

- [U2] F R2' U' R U2 R U R' U R' U R2 F'
- [U2] R F U' R2 U2 R U R' U R2 U F' R'

#### Subcase 5

- R2 D R' U' R D' R' U' R' U R U' R' U' R U' R'
- [U2] R U R' U R U R' U' R U R D R' U R D' R2'

#### Subcase 6

- R2' D' R U R' D R U R U' R' U R U R' U R
- [U2] R' U' R U' R' U' R U R' U' R' D' R U' R' D R2
- R' U' R U F' R' F U2 F' R F U' R' U R

#### Subcase 7

- [U] R U2 R' U' F' R U2 R' U' R U' R' F R U' R'
- r U R' U R U' R' U R U' x' R U' R' U F' L'
- [U2] r' U' F R' F' R U' R U R' U' R U R' U r
- R2' D' R U R' (U' D) R U' R' U2 R2 U' R' U' R
- [U2] S' R' U' R S U' R' U F' U F R

#### Subcase 8

- r' U' R U' R' U R U' R' U R' F R F' U r
- R' F' U' F U' R U S' R' U R S

#### Subcase 9

- R (U D') R U R' D R2 U' R' U' R2 U2 R
- [U] r U2 R' U' R U R' F R' F' R U' R U' r'
- [U2] R F' U' R2 U' F U F' R2 U F R'

#### Subcase 10

- [U2] R U2 R' U R' D' R U R' D R2 U' R' U R U' R'
- [U2] R' U R U F U R' U' R F' U' R' U' R
- [U'] F' R U F2 U R' U' R F2 U' R' F

#### Subcase 11

- [U'] r U R' U R' F R F' R U' R' U R U2 r'
- [U'] R' U' R U R' U' R2 D R' U R D' R' U R' U2 R

#### Subcase 12

- R' U R U F R' U R U' F' U' R' U' R
- [U] R U R' U' R U R2 D' R U' R' D R U' R U2 R'
- [U] F' R U F2 R' U R U' F2 U' R' F

### Pi3: Lines

#### Subcase 1

- [U2] r' F R F' r U' R' U' R U' R'

#### Subcase 2

- [U'] R U R' U F' R U2 R' U2 R' F R
- R U' r' F R' F r U L' U L

#### Subcase 3

- [U'] F U R U2 R' U R U R' F' R U2 R' U' R U' R'
- [U'] R2 D R' U R D' R2' U R U2 R2' U' R U' R' U2 R
- [U] R U2 R2 U' R2 U' R D' r U2 r' D R2

#### Subcase 4

- R2 U R' U' R' U2 R' U2 R U R' D R' U R D'
- R2 U' R U R U2 R U2 R' U' R D' R U' R' D
- [U2] R U2 R' U' R U L' U2 L U2 R' U' L' U L

#### Subcase 5

- r U' r' U' r U r' U' (l R) U' R' U l'
- r U' r' U' r U r' F R' F' R2 U' R'

#### Subcase 6

- r' U r U r' U' r U R2 F R F' R
- [U2] R' F R U R' F' R U (r' L') U L U' r

#### Subcase 7

- [U2] r' F R F' r U' R2' U' R2 U' R' U R' U R
- R' U' R U R2 F' R U R U' R' F U' R U R' U R
- r U R' U R U2 r' U' L' U2 L U2 r U' r' F

#### Subcase 8

- [U2] R' F' r U' r' F2 R U R U2 R' U2 R' F R F'

#### Subcase 9

- R U R' U R2 D R' U' R D' R2 U R U2 R'
- R U2 R D' R U' R' D R' U' R2 U2 R

#### Subcase 10

- R' U' R U' R2' D' R U R' D R2 U' R' U2 R

#### Subcase 11

- [U2] R' U2 R' F' R U R U' R' F U R U' R' U2 R
- [U'] R2 D R' U2 R D' R2 U' R2 D R' U' R D' R2

#### Subcase 12

- [U2] R' U R U' R' U R U R' U2 r' F R F' r
- [U] R2 D' R U2 R' D R2 U R2 D' R U R' D R2
- L U2 r U r' U' r' F r F' U' r' F r U2 L'

### Pi4: Diagonals

#### Subcase 1

- [U] F U R U' R' U R U2 R' U' R U R' F'

#### Subcase 2

- R2' F R U R U' R' F' R U' R' U' R U R' U R
- [U'] R U R' U R U2 R' F U R U2 R' U R U R' F'
- [U] R U2 R2' U' R U' R' U2 F R U R U' R' F'

#### Subcase 3

- [U'] L' U' L U' r' F2 r2 U R' U' r' F R F'

#### Subcase 4

- [U'] R U R' U R U2 R2 U' R' F R U R U' R' F' R
- [U'] R U R' U R U2 R' l' U' L U R U' r' F
- [U] F U R U2 R' U R U R' F' R U R' U R U2 R'

#### Subcase 5

- F R U R' U' R' F' R U2 R' U' R2 U' R2' U2 R
- [U2] F' r U r' U2 L' U2 L U R' F' r U' r' F2 R
- R U R' F' R U R' U' R' F R2 U R' U' R U R' U' R U' R'

#### Subcase 6

- [U] R U R2 F' R U R U' R' F U R U' R' U R U2 R'
- F R' F' R U2 R U2 R' U' r U R' U R U2 r'

#### Subcase 7

- [U'] F U' R U' R' U R U R' U2 R U2 R' U F'

#### Subcase 8

- [U'] R F U R2' U2 R2 U R2' U R2 F' R'
- [U2] R' D R' U R U' R' U' R U2 R' U2 R D' R
- [U] R2 D' R U' R' D R U R' D' R U R' D R U R U' R' U' R

#### Subcase 9

- [U2] R U R D R' U' R D' R U' R U' R' U2 R

#### Subcase 10

- [U2] R' U' R' D' R U R' D R3 U R' U R U2 R'
- F R U' R' U R U R2' F' R U2 R U' R' U R U2 R'

#### Subcase 11

- R' U' F' R U R' U' R' F R2 U2 R' U2 R

#### Subcase 12

- [U'] R U R' U R U' R' U' R' F' R U2 R U2 R' F
- [U] F R2 U' R2 U R2 U S R2 f'

### Pi5: BL-FR diagonal

#### Subcase 1

- [U] F U R U' R' U R U' R2 F' R U R U' R'

#### Subcase 2

- [U] F U R U2 R' U2 R U R2 F' R U2 R U2 R'
- [U'] F R' F2 r U' r' F' R F' R U2 R'
- r' F2 r F' r U' R' U' R U2 r' F

#### Subcase 3

- [U'] R U R' U R U' R' U F2 r U2 r' U' r' F r
- f R U R2' D' R U' R' D R S' R U R' U' F'
- [U2] R' D' R U R' D R U2 R U2 R' U R U' R' U' R U' R'

#### Subcase 4

- [U] R U R' U' R U R2 D' R U R' D R U R U' R' U R U2 R'
- F U R U' R2 F' R2 U R' F' U' F U2 R U' R'
- [U'] R2 D' R U2 R' D R2 U R' U R U' R' U2 R U R' U R

#### Subcase 5

- [U2] R' U2 R U R' U' R U R2 F R U R U' R' F' R

#### Subcase 6

- [U] R' U' R' F2 R2 U L' U2 L U' R2 F2 R2
- R B' R' U' R U l U (l' R') U R U' R' U R U2 R'
- R U' R' U' R U' R' U R U R' U R' F' R U R U' R' F
- [U2] r U' r' U' L U r U r2' F r U' L' U L U2 L'

#### Subcase 7

- [U] R' F R F' r U R' U R U2 r' U' R U' R'
- [U] r' F R F' r U R' U R U2 R' U' R U' R'
- [U] R' U' R U' B2 R' U2 R U2 l U2 l'

#### Subcase 8

- R' F2 R U2 R U2 R' F2 U' R U' R'

#### Subcase 9

- [U'] R' U' R U' R' U R U' R' U R' D' R U R' D R2

#### Subcase 10

- [U] R2' F2 R2 U' R' U' R' F2 R2 U R' F2 R
- [U2] R2 D R' U R D' R' U R' U' R U R' U' R U' R'
- [U'] L U2 L' U' L U' (L' r') F R F' r U R'

#### Subcase 11

- R' U' R' D' R U' R' D R2 U R' U' R U R' U R
- R' U2 R U R' U' R U F R' U R U' F'
- R' U2 R U R' U' R U2 z U R' D' R D U'

#### Subcase 12

- [U] R U R' U R U' R' U R2 D R' U' R D' R' U' R'
- [U] F U R U' R2 F' R U2 R U' R' U' M' U R U' r'
- [U] r' R F R' F' r U2 R U' R' U R U2 R'

### Pi6: FL-BR diagonal

#### Subcase 1

- R U R' U' R' F R2 U R' U' R U R' U' F'

#### Subcase 2

- [U2] R U2 R' U2 R' F R2 U' R' U2 R U2 R' U' F'
- [U2] R U2 R' F R' F r U r' F2 R F'
- [U'] F' r U2 R' U R U r' F r' F2 r
- [U2] r' F R F' r U R' U r' F R F' r U R'

#### Subcase 3

- [U'] F U R U' R' S R' D' R U R' D R2 U' R' f'
- r' F' r U r U2 r' F2 U' R U R' U' R U' R'
- [U2] R U R' U R U R' U' R U2 R' U2 R' D' R U' R' D R

#### Subcase 4

- [U] R U2 R' U' R U R' U' R' D' R U' R' D R2 U' R' U R U' R'
- [U'] R' U' R U R' U' R2 D R' U' R D' R' U' R' U R U' R' U2 R
- [U] R' U2 R (U' D') R2 D R2 U' R' D' R D R' U R2

#### Subcase 5

- R U2 R2' U' R2 U' R' U2 R' F R U R' U' R' F' R2
- [U] R2' F2 R2 U r' F2 r U' R2' F2 R U R
- [U2] R' L' D2 R U2 R' D2 R L U L' U L

#### Subcase 6

- R' F R U R' U' R' F' R2 U' R' U R U' R' U2 R

#### Subcase 7

- [U'] R U R' U F2 R U2 R' U2 R' F2 R

#### Subcase 8

- R U R' U R U2 R' U' R U' r' F R' F' r
- R U R' U r U2 R' U' R U' r' F R' F' R
- [U2] r U2 r' U2 L' U2 L F2 U L' U L

#### Subcase 9

- [U] R U R' U R U' R' U R U' R D R' U' R D' R2
- [U'] R' F2 R U' R2' F2 R U R U R2' F2 R2

#### Subcase 10

- [U'] R' U2 R U R' U R2 U' r' F R' F' r
- [U2] R2' D' R U' R' D R U' R U R' U' R U R' U R

#### Subcase 11

- R U R D R' U R D' R2 U' R U R' U' R U' R'
- R U2 R' U' R U R' U2 r' F R F' M'

#### Subcase 12

- [U2] F U R' U' R F' U' R' U R U' R' U2 R
- [U'] R' U' R U' R' U R U' R2 D' R U R' D R U R

---

## Set H

*Opposite corner swap — H shape*

### H1: 2GLL

#### Subcase 1

- R U R' U R U' R' U R U' R' U R' U' R2 U' R' U R' U R
- [U] S R' U2' R U R' U' R U2 R U R U' R' U S'
- [U] R' U R' U' R3 U' R' U R U R' U2 R' U' R U R' U' R U' R'

#### Subcase 2

- R U R' U R U2 R' U' R' U2 R U R' U R

#### Subcase 3

- [U'] R U2 R' U' R U R' U' R U' R'

#### Subcase 4

- [U'] R' U2 R U R' U' R U R' U R
- [U] L' U2 L U L' U' L U L' U L

#### Subcase 5

- [U2] R U R' U R U' R' U R U2 R'

#### Subcase 6

- R' U' R U' R' U R U' R' U2 R
- [U2] L' U' L U' L' U L U' L' U2 L

#### Subcase 7

- [U] R U2 R' U' R U' R' U' R' U' R U' R' U2 R

#### Subcase 8

- [U] R' U2 R U R' U R U R U R' U R U2 R'

### H2: Diag

#### Subcase 1

- [U] F U R U' R' U R U' R' U R U' R' F'
- [U] F R U R' U' R U R' U' R U R' U' F'

#### Subcase 2

- R U' L' U R' U' L R U' L' U R' U' L
- x' U' R U' R' U R' F2 R U' R U R' U
- F R' F R F' R U2 R' F R' F' R F'
- R' U' R' D' R U R' D2 R' U R D' R' U' R'

#### Subcase 3

- [U'] R U R' U y' R' U R U' R2' F R F' R
- [U2] f R f' U R' U R U' R2' F R F' R

#### Subcase 4

- [U'] R' U' R U' y R U' R' U (l R) U' R' U l'
- R' F R' F' R2 U R' U' R U' f R' f'
- F' U' F U' R U' R' U (l R) U' R' U l'

#### Subcase 5

- R' F' R U R' U' R' F D' R U2 R' D R U R U' R' U' R
- [U] r U2 R2 F R F' R U2 r2' F2 r U r' F r
- [U] R U' R2 U' F2 U' R2 U R2 U F2 R2 U R'

#### Subcase 6

- R' U' F' U F R U' F U R U' R' U R U' R' F'
- [U] L' U' L U' L' U2 L U r U2 R2 F R F' R U2 r'
- [U] R' U2 R U F R' U R' D' R U' R' D R U R U' F'
- [U] R U' R2 F2 U' R2 U' R2 U F2 U R2 U R'

#### Subcase 7

- r U2 R2' F R F' R U2 (r' L') U' L U' L' U2 L
- F U R' F R2 U' R' U F' r' F r R U' R' F'
- L' U L U' L' U' L U R' U' R U L' U' L U2 R' U' R
- R' U2 R U R' U R U R' U' R U R' F' R U R' U' R' F R2

#### Subcase 8

- R U' R' U R U R' U' L U L' U' R U R' U2 L U L'
- R' F2 r2 U' r' F r' F2 R2 U R' U R U2 R'
- R U2 R' U' R U' R2' F2 r F' r U r2' F2 R

### H3: Corner line

#### Subcase 1

- R U R' U R U r' F R' F' r
- R U R' U R U L' U R' U' L
- [U2] F' r U R' U' r' F U2' R U R' U R

#### Subcase 2

- R' F' R U2 R U2 R' F U' R U' R'
- [U2] L' U' L U' r' F' R F' r U R'

#### Subcase 3

- [U] R U R' U R U2 R' F R U' R' U' R U2 R' U' F'

#### Subcase 4

- R' U' R D' R U' R' U2 R U2 R U R U' R2' D
- [U] R U R' U' L' U2 R U2 R' U L U' L' U2 L
- [U'] r' F' r U R U2 L' U2 L U' R' U R U2 R'

#### Subcase 5

- [U'] R U R2' F R F' r U' r' U r U r'
- [U'] l U' R U (R' l') U r U' r' U r U r'

#### Subcase 6

- [U] R' F R' F' R2 U' r' U r U' r' U' r
- [U'] r' U L' U' (L r) U' R' F R U' R' F' R

#### Subcase 7

- R' F' R U2 R U2 R' F R' U' R2 U' R' U R' U R
- R' U2 R' D' R2 D2 R' U R D2 R' U R' D R2
- F R' F' R U2 R U2 R' U' R' F2 r U r' F R

#### Subcase 8

- [U2] R' U' R U' R' U F' R U R' U' R' F R2 U' R' U R

#### Subcase 9

- [U'] R U2 R' U' R2 D R' U R D' R2' U' R U' R'
- [U2] R2 D R' U2 R D' R U' R2' U' R2 U2 R

#### Subcase 10

- [U] R' U2 R U R2' D' R U' R' D R2 U R' U R

#### Subcase 11

- [U'] R' U2 R U R' U' F' R U R' U' R' F R U2 R

#### Subcase 12

- [U2] R2' D' R U' R' D R2 U' R2 D' R U2 R' D R2
- R2 U' R2' U F R2 U R2' U' F' R2 U R2'

### H4: Corner column

#### Subcase 1

- F R U' R' U R U2 R' U' R U R' U' F'
- [U2] F U R U' R' F' U2 R U R' U' R' F R F'

#### Subcase 2

- [U2] R U R' U R U' R2' F' R U2 R U2 R' F R U' R'
- [U] F R U R' U' R' F' U2 R U R' U R2 U2 R'
- R' U' R U' R' U R U R' F R U R' U' R' F' R2

#### Subcase 3

- [U] F R' F' r U R U' r2 F2 r U L' U L
- F U R U' R' F' r' F' r U r U' r' F
- F U R U' R' S U R' U' R U R U' f' / B'

#### Subcase 4

- [U'] R' U' F' U F R U R U R' U' R' F R F'
- F' U' L' U L F R U R' U' R' F R F'
- [U'] F' r U R' U' r' F R2 U2 R' U' R U' R'
- R U R' U' R' F R U R U' R' F' R U R' U R U2 R'

#### Subcase 5

- [U] R U2 R' U' R U R' U' F' R U R' U' R' F R2 U' R'

#### Subcase 6

- [U2] R' F' R U R' U' R' F D' R U' R' D R U2 R
- R' U2 R2 U R2 U R U2 R' F R U R U' R' F'

#### Subcase 7

- [U2] F U' R U2 R' U2 R U' R' U' R U R' U F'
- R' B' R2 U R2 U R2 U2 R2 U B R

#### Subcase 8

- [U2] R' F R U R' U' F' R U' R' U R' F R F' U R
- [U2] R F R2' U' R2 U' R2' U2 R2 U' F' R'
- F R' F' R2 U2 R' U R U2 R' U R U' R2' F R F'

#### Subcase 9

- [U] R U2 R2' F U' R2 U' R2 U F' U R
- R' U2 R U R' U R' D R' U R D' R' U' R'

#### Subcase 10

- [U] R U2 R' U' R U R' U2 R' F R2 U' R' U' R U R' F'
- [U2] R U2 R' U' R U' R D' R U' R' D R U R

#### Subcase 11

- [U] R' U2 R U2 R2 F' R U R U' R' F U R

#### Subcase 12

- [U'] F' R U2 R' U2 R' F R U R U R' U' R U' R'
- [U2] (F B') R2 B R2 U' R2 U' R2 U R2 F'

---

## Set Sune

*Three corners twisted — Sune*

### S1: 2GLL

#### Subcase 1

- R U R' U R U2 R'

#### Subcase 2

- [U'] R' U2 R U R' U R

#### Subcase 3

- R U' R' S R2 S' R' U2 R2 U' R2 U R
- R U R2 U' R2 U2 R' S R2 S' R' U' R
- R U R' U R U2 R' U R U R' U R' U' R2 U' R' U R' U R
- [U'] R' U R2 U R' U R U2 R U2 R U R' U R2

#### Subcase 4

- R U R2' U' R2 U' R2' U2 R2 U2 R'

#### Subcase 5

- R' U2 R2 U2 R2' U' R2 U' R2' U R

#### Subcase 6

- [U'] R' U2 R2 U R2' U R U' R U' R'
- [U2] R' U' R U' R U R2' U R2 U2 R'

#### Subcase 7

- [U'] R U R' U' R' U2 R U R U' R' U R' U R

#### Subcase 8

- [U'] R' U' R U R U R' U' R' U R U R U' R'
- R' F' U' F U R F U R U' R' F'

#### Subcase 9

- S r U R' U R U2 r' U2 S'
- [U'] R U R' U' R' U2 R U R' U R U' R U' R'
- [U2] R U' R' U' R U2 R' U2 R U R' U2 R U R'

#### Subcase 10

- [U'] R2 U R' U' R' U' R U2 R' U' R2 U' R2'
- R U' R' U R U R2 U' R U' R U R2 U R
- [U'] S' U2 l' U2 L U L' U l S

#### Subcase 11

- R U R' U R U' R' U R' U' R2 U' R' U R' U R

#### Subcase 12

- R U R2' F' R U2 R U' R' U' R' F R2 U' R'
- [U'] R U' R U R U R U' R' U' R U2 R U R' U R

### S2: Diag

#### Subcase 1

- R' U R U2 R' U R U2 R D R' U' R D' R'
- [U2] r' F2 R F' r U R' U L' U L
- R' F R f' U R U R' U2 f R' F' R

#### Subcase 2

- F' R U2 R' U2 R' F2 R U R U' R' F'
- [U] R' D' R U' R' D R U2 R U R' U2 R U R'
- [U2] R U R' U r' F R F' r U2 R'

#### Subcase 3

- F U' R' U R U F' R U R2' U R2 U2 R'
- [U'] R2 F' R U R U' R' F R U2 R U R2 U R2 U2 R'

#### Subcase 4

- L' U2 R U' R' U2 L U R U' R' U R U2 R'
- [U'] R U2 r' F R' F' r R U' R' U R U2 R'

#### Subcase 5

- R' U2 R U R' U' R F U' R' U' R U F'

#### Subcase 6

- R' U R' D' R2 U2 R' U' R U' R2' D R U' R
- [U] F' R U R' D R U R' (U' D') R U' R' F
- R' U R U2 R' U2 R' F' R U R U' R' F U' R

#### Subcase 7

- F R U' R2' U2 R U R' U R2 U R' F'
- [U2] R U R' F' R U R' U R U2 R' F R U' R'

#### Subcase 8

- [U] R2 U R2' F' R U2 R' U' R U' R' F R2 U' R2'

#### Subcase 9

- [U'] R' U' F U R U' R' F' R2 U R' U' R' F R F'

#### Subcase 10

- R U R2' F2 R U2 R U2 R' F2 U R U2 R'
- R' U2 R U R' U R2 U' R' U' R U R D R' U R D' R2'

#### Subcase 11

- [U'] R U' R2' (D' U2) R U R' (U D) R2 U R'

#### Subcase 12

- [U] F U R' F R F' R U' R' U R U' R' F'

### S3: Niklas

#### Subcase 1

- R U' r' F R' F' r
- R U' L' U R' U' L / r
- [U2] z U R' D' R U' R' D

#### Subcase 2

- R2 D R' U2 R D' R' U' R' U R U2 R'

#### Subcase 3

- [U] R' U2 R U R' U' R' D' R U2 R' D R2

#### Subcase 4

- [U] R' U' R' U R2 D' U2 R U R' (U' D) R'
- R U R' U R U2 R U R' U R' U' R U' R2' (U' D) R' U R D'

#### Subcase 5

- [U'] R' (U' D) R' U R D' U2 R2 U R' U' R'
- R U R' U R' U' D' R U R' D R U' R' U R2 U2 R'

#### Subcase 6

- R U R' U R U' R' (U' D) R2 U' R U' R' U R' U R2 D'
- F R2 D R' U R D' R2' U' R U R' U' R U R' U' F'

#### Subcase 7

- [U2] R U R' F' R U R' U R U' R' U' R' F R2 U' R'
- [U'] R2 U R U' R2' U' R U R' D R' U R D'
- R U R' U R U R' U' R U R D R' U' R D' R' U2 R'

#### Subcase 8

- [U'] R' U F U2 r U' r' U' R U' R' F' R
- [U'] R' U2 R U R' U' R U2 R' F R U R' U' R' F' R2
- [U2] F' R' U' R F R' U2 R U F' R' U2 R F

#### Subcase 9

- [U] R U R' U R U' R2' D' R U R' D R2 U2 R'
- [U] R U2 R' U2 R' F R2 U R' U' R U R' U' F'

#### Subcase 10

- R U R' U R U' R' U' R' F R2 U' R' U' R U R' F'
- [U] R' U2 R U R' U' R' D' r U2 r' D R2

#### Subcase 11

- [U'] R' U2 F' R U R' U' R' F R U2 R

#### Subcase 12

- R2 D r' U2 r D' R' U' R' U R U2 R'

### S4: Diag Niklas

#### Subcase 1

- L' R U R' U' L U2 R U2 R'

#### Subcase 2

- f R' F' R U2 R U2 R' U2 S'

#### Subcase 3

- [U] R' D' R U R' D R2 U R' U2 R U R'

#### Subcase 4

- [U2] R2' D' r U2 r' D R2 U R' U R

#### Subcase 5

- F U R U' R' S R' F' R U R U' R' S'

#### Subcase 6

- [U] R' U2 R U R2' D' R U' R' D R U2 R

#### Subcase 7

- R' U2 R U R' U R' D' R U2 R' D R U2 R
- [U2] R' F' R U R' U' R' F R U' R U R' U' R U R' U R

#### Subcase 8

- [U2] R2' D' R U2 R' D R2 U R' U R
- R U R' U R U2 (l' R2') D2 R U R' D2 R U' R

#### Subcase 9

- [U'] F R' F' r U2 R' D' R U' R' D R2 U' r'
- [U] F R U R' U' R' F' R U R2 D R' U' R D' R2'
- R' U2 R U R' U R' D' r U2 r' D R U2 R

#### Subcase 10

- [U] F R' U' R2 U' R2 U2 F R F' R U' R' F'
- [U] R' U2 R U R2' D' R U R' r U2 r' D R U2 R
- [U'] R' U2 R2 U R2 (U D') R U R' D R U2 R U' R'

#### Subcase 11

- F R U R' U' R' F' R U2 R U' R' U R U2 R'
- R' U2 R U R D R' U R D' R2' U R U' R' U R

#### Subcase 12

- R2' F R U R U' R' F' R U' R' U R
- F R U' R' U R U R2' F' R U2 R U2 R'

### S5: Anti diag Niklas

#### Subcase 1

- [U2] R' U2 R U F R' U R U' F'
- L' U2 L U2 l F' L' F M'

#### Subcase 2

- [U] L' U2 L U F L' U' L U L F' L2 U L
- [U2] S' U2 L' U2 L U2 L F' L' f
- S U2 R' U2 R U2 x' R U' R' D

#### Subcase 3

- R' U R U2 R' U R2 D R' U R D' R'
- [U'] R U R' U R2 D R' U' R D' R' U' R'

#### Subcase 4

- [U2] R U R' U R2 D r' U2 r D' R2'

#### Subcase 5

- [U'] R' U' R U R2 U' R' U' R (U D') R U R' D R'
- [U'] r U' r' U' r U r' F R' F' R2 U R' U' R U' R'
- S' r' F' r U r U' r' S L' U' L U F

#### Subcase 6

- R U R' U R U' R2' F' R U R U' R' F R U' R'
- [U] R U2 R D R' U' R D' R2' U R U2 R'

#### Subcase 7

- [U2] R U R' U R2 D R' U2 R D' R2'

#### Subcase 8

- R U2 R D R' U2 R D' R' U R' U R U2 R'

#### Subcase 9

- [U'] R2 D' R U' R' D R2 F R' U R U' F'
- [U] R' F R U R' U' R' F' D' R U R' D R2

#### Subcase 10

- F' R U R' U R U2 R' F U R U' R' U2 R U' R'

#### Subcase 11

- [U] R U R' U' R U R2' D' R U R' D R U R U2 R'

#### Subcase 12

- R U R2' F' R U2 R U2 R' F R U' R'

### S6: sh*tsune

#### Subcase 1

- R U R' U' R' F R F' r U R' U R U2 r'
- [U2] R2' D' R U' R' D R U' R U R' U R

#### Subcase 2

- [U'] F R' U2 R F' R' F U2 F' R
- R B R2' D2 R U2 R' D2 R U2 R B' R'
- R' D R2 D' R2' U R2 D R2' D' R2 U' R'
- [U] x D R2' D2 R U2 R' D2 R U2 R D'

#### Subcase 3

- [U'] R U R' U R U' R D R' U' R D' R2'

#### Subcase 4

- [U] F U R U' R' U R U' l U' R2' D' R U R' (x)
- R U R' U R' F R F' R U' R' F' U F R U' R'
- [U] R D R' U2 R D' R2' U R U2 R' U' R U' R' U' R

#### Subcase 5

- F R U' R' U R U2 R2' F R F' R' F R F' U' F'
- (R U R' U) (R' U' R U) R' D' R U' R' U D R2 U2 R'
- [U'] R' U2 R' U2 R F' R U R' U' R' F U2 R U2 R
- R' U2 R' B2 D' r U2 r' D B2 R2

#### Subcase 6

- [U'] R' U2 R U2 R' U R U2 R' U r' F R F' r
- [U'] R' U2 R F U R D r' U2 r D' R' U F'
- [U'] F R' U R U F' R' U F U F' R

#### Subcase 7

- [U'] R U R' U R U' R D R' U R r' U2 r D' R2'
- [U2] R2' D' r U2 r' R U R' D R U' R U R' U R

#### Subcase 8

- R U' R' U' R U R D R' U2 R D' R2' U R U2 R'
- [U] R' U2 R U R2' D' R U2 R' D R U R U' R' U' R

#### Subcase 9

- [U2] R U2 R' U' R U R' U' R U R D R' U2 R D' R2'

#### Subcase 10

- [U2] R U R' U R U' R D R' U R D' R' U2 R'
- [U2] R U R' U R' D' R U R' D R U' R U2 R'

#### Subcase 11

- [U] R' U' R U' R2' F' R U R U' R' F U2 R

#### Subcase 12

- [U'] R' U2 R' D' R U R' D R U' R U R' U R

---

## Set As

*Three corners twisted — Anti-Sune*

### As1: 2GLL

#### Subcase 1

- L' U' L U' L' U2 L
- [U2] R' U' R U' R' U2 R

#### Subcase 2

- [U'] R U2 R' U' R U' R'

#### Subcase 3

- [U2] R' F2 R D R' D' F2 U' R2 U R' U' R2
- [U] R2' D' R U2 R' D R U R' F R U R U' R' F' R
- [U2] R2' U' S R2 S' R2' U R U' R U' R' U2 R
- R U R' U R' U' R2 U R2' U2 R S R2 S'

#### Subcase 4

- [U2] R' U' R2 U R2' U R2 U2 R2' U2 R

#### Subcase 5

- [U2] R U2 R2' U2 R2 U R2' U R2 U' R'

#### Subcase 6

- R U R' U R' U' R2 U' R2' U2 R
- [U'] R U2 R2' U' R2 U' R' U R' U R

#### Subcase 7

- [U'] R' U' R U R U2 R' U' R' U R U' R U' R'

#### Subcase 8

- [U'] R U R' U' R' U' R U R U' R' U' R' U R

#### Subcase 9

- S' l' U' L U' L' U2 l U2 S
- [U'] R' U' R U R U2 R' U' R U' R' U R' U R
- R' U R U R' U2 R U2 R' U' R U2 R' U' R

#### Subcase 10

- [U'] R2 U' R' U R U R' U2 R' U R2 U R2'
- [U'] R U R' U' R U R2' U' R2 U' R' U R U' R' U R' U R

#### Subcase 11

- R U R' U R' U' R U' R' U2 R U R U' R'

#### Subcase 12

- [U'] R U R2' F' R U R U R' U2 R' F R2 U' R'

### As2: Diag

#### Subcase 1

- [U'] R U' R' F' R U R' U' R' F R2 U' R' U2 R U' R'
- [U2] R U' R' U2 R U' R' U2 R' D' R U R' D R

#### Subcase 2

- [U] R D R' U R D' R' U2 R' U' R U2 R' U' R
- R' F R f' U2 R U' R' U' f R' F' R
- [U2] L' U' L U' R U' r' F R' F2 r

#### Subcase 3

- [U] R U2 R2' U' R2 U' R' F U' R' U' R U F'

#### Subcase 4

- [U] F U' R' U R U F' R' U R U' R' U2 R
- [U] R U R' U R U' R' U r' F R F' r U2 R'
- R2' F' R U R U' R' F R U2 R' U R U' R' U2 R

#### Subcase 5

- [U] F R U' R' U R U2 R' U' F' R U R' U' R' F R F'
- [U] R U2 R' U' R U R' r' F R F' r U2 R'

#### Subcase 6

- [U] R2 U R2 F' R U R' U R U2 R' F R2 U' R2

#### Subcase 7

- F R U' R2' U' R U' R' U2 R2 U R' F'
- [U2] R U R' F' R U2 R' U' R U' R' F R U' R'

#### Subcase 8

- [U2] R U R' U' R' U' F U R2 U' R' U R U' R' F'
- [U] F' R U R' (U D) R U' R' D' R U' R' F
- R' U R' D' R2 U R' U R U2 R2' D R U' R
- R' U F' R U R' U' R' F R U2 R U2 R' U' R

#### Subcase 9

- F R' F' R U R U' R2 F R U R' U' F' U R

#### Subcase 10

- [U2] R U2 R' U' F2 R U2 R' U2 R' F2 R2 U' R'
- [U2] F' U2 R' D R U' R' D' R f R' F R f'

#### Subcase 11

- [U] R U' R2' (U' D') R U' R' (D U2) R2 U R'
- [U'] R' U R2 (D U2) R' U' R (U' D') R2' U' R

#### Subcase 12

- [U] F R U R' U' R U R' F R' F' R U' F'

### As3: Jean-Niklas

#### Subcase 1

- r' F R F' r U R'
- [U2] z D' R U R' D R U'

#### Subcase 2

- [U2] R2' D' R U2 R' D R U R U' R' U2 R
- [U2] R' F' R U R' U' R' F R2 U' R' U R U' R' U2 R
- F U' R' U' R U F' U2 R' U R U' R' U2 R

#### Subcase 3

- [U] R U2 R' U' R U R D R' U2 R D' R2

#### Subcase 4

- [U] R U2 R' F' R U R' U' R' F R U' R U R' U R U R'
- [U'] R U' R2' D' R U R' D R2 U' R' U R U2 R' U2 R U' R'
- [U'] R U2 R' U' R U' (R' l') U R' D2 R U' R' D2 R2
- [U] R U R U' R2' D U2 R' U' R (U D') R

#### Subcase 5

- r' F R F' r U2 R' U R' U' R2 U' R' U R' U R
- [U'] R (U D') R U' R' (U2 D) R2 U' R U R

#### Subcase 6

- [U'] F U R U' R' U R U' R' U R2 D R' U' R D' R2' F'
- [U] F R U' R' F U R U' R' U R U' R2' F' R U F'

#### Subcase 7

- R' U' R D' R U' R' U R2 U R' U' R2 D
- [U'] R U R2' F' R U R U R' U' R U' R' F R U' R'

#### Subcase 8

- R2' F R U R U' R' F' R U2 R' U R U' R' U2 R
- R' U R U R' U' R' D' R U R' D R U R U' R' U2 R
- R' F R U R' U r U r' U2 F' U' R

#### Subcase 9

- R' U2 R' F' R U R U' R' F U2 R

#### Subcase 10

- [U] R U2 R' U' R U R D r' U2 r D' R2'

#### Subcase 11

- F U R U' R' U R U' R2' F' R U2 R U2 R'
- [U] L U2 F L' U' L U L F' L' U2 L'

#### Subcase 12

- [U2] R2' D' r U2 r' D R U R U' R' U2 R

### As4: Diag Niklas

#### Subcase 1

- [U] F U R' U' R F' U' R' U2 R

#### Subcase 2

- f' L F L' U2 L' U2 L U2 S

#### Subcase 3

- [U] R D R' U' R D' R2' U' R U2 R' U' R
- [U2] R' U' F' R U R' U' R' F R2 U' R' U R
- [U'] R U R D R' U R D' R2' U' R U' R'

#### Subcase 4

- R2 D r' U2 r D' R2' U' R U' R'

#### Subcase 5

- [U'] R U R' U R U' R2 F R F' r U' r' U r U r'

#### Subcase 6

- [U] R U2 R' U' R2 D R' U R D' R' U2 R'
- [U2] R U R' F' R U R' U' R' F R2 U R' U' R U' R'

#### Subcase 7

- [U2] R U2 R' U' R U' R D R' U2 R D' R' U2 R'

#### Subcase 8

- R2 D R' U2 R D' R2' U' R U' R'

#### Subcase 9

- [U2] F U R' U' R F' R2' D' R U R' D R2
- [U2] R2' D' R U' R' D F R U R U' R' F' R

#### Subcase 10

- R2 D R' U2 R D' R3' U' R2 U' R' U R' U R
- [U] r' F R F' r U' R D R' U2 R D' R2'

#### Subcase 11

- [U2] R U2 R' U' R' D' R U' R' D R2 U' R' U R U' R'
- [U] R' U' R U' R' F' R U R' U' R' F R U R U' R' U2 R

#### Subcase 12

- [U2] R U R' F' R U2 R' U2 R' F R2 U' R'
- [U] R U R' U R U' R' U R2 D R' U2 R D' R2'
- L2 F' L' U' L' U L F L' U L U' L'

### As5: Anti diag Niklas

#### Subcase 1

- R U2 R' U2 r' F R F' M'

#### Subcase 2

- [U'] R U2 R' U' F' R U R' U' R' F R2 U' R'
- [U2] S U2 R U2 R' U2 R' F R f'

#### Subcase 3

- [U2] R U' R' U2 R U' R2' D' R U' R' D R

#### Subcase 4

- R' U' R U' R2' D' r U2 r' D R2

#### Subcase 5

- S R U R' U' R' F R S' R U R' U' F'

#### Subcase 6

- [U] R' U2 R' D' R U R' D R2 U' R' U2 R

#### Subcase 7

- R' U' R U' R2' D' R U2 R' D R2

#### Subcase 8

- [U2] R' U2 R' D' R U2 R' D R U' R U' R' U2 R

#### Subcase 9

- [U] R2 D R' U R D' R2' U' R' F R U R U' R' F'
- [U2] R' U2 R' D' r U2 r' D R U' R U' R' U2 R
- [U'] R2 D R' U R D' R2 U' r' F R F' M'

#### Subcase 10

- [U'] R U R' U' R U' R' F' R U R' U R U' R' U' R' F R
- [U2] R U R' U R' U' R2 U' R D' R U2 R' D R2
- [U'] R U R' U2 R' D' R U' R' (U' D) R2 U' R2 U2 R

#### Subcase 11

- R U2 R' U' R U R' U2 R' F R U R U' R' F'
- [U] R' U' R U R' U' R2 D R' U' R D' R' U' R' U2 R

#### Subcase 12

- [U'] R U2 R' U2 R' F R2 U' R' U' R U R' F'
- [U2] R' U' R U R' F R U R' U' R' F' R2

### As6: Jean-Pétard

#### Subcase 1

- R2' D R' U R D' R' U R' U' R U' R'

#### Subcase 2

- R2 U R' U' R D R' U2 R D' R' U' R U' R2
- [U2] x D R' U2 R' D2 R U2 R' D2 R2 D'
- R' F U2 F' R F R' U2 R F'
- [U] F' L U2 L' F L F' U2 F L'

#### Subcase 3

- [U'] R' U' R U' R' U R' D' R U R' D R2

#### Subcase 4

- [U] R' D' R U2 R' D R2 U' R' U2 R U R' U R U R'
- [U'] R U2 R2' D' U' R U R' D R U' R' U R U' R U' R'

#### Subcase 5

- R' U R U R' U R U2 R' U' R2 D R' U2 R D' R'
- [U2] R' U' R U' R U R' U' R D R' U R (U' D') R2' U2 R
- [U2] l U' R' D R2 U l' U R' U' R U R' U' F'

#### Subcase 6

- R' F U' F' U' R F U' R' U' R F'
- [U] R' U2 R U R' F' R U R' U' R' F R2 U2 R' U2 R
- F U' R D r' U2 r D' R' U' F' R' U2 R

#### Subcase 7

- [U'] R' U' R U' R' U R' D' R U' M' U2 r' D R2
- [U'] R' U' R U' R' U R' D' R U' R' r U2 r' D R2
- R2 D r' U2 r R' U' R D' R' U R' U' R U' R'

#### Subcase 8

- [U2] R' U R U R' U' R' D' R U2 R' D R2 U' R' U2 R
- R' U' R U' R U R' U' R' U2 F R U R U' R' F'
- [U] R U2 R' U' R2 D R' U2 R D' R' U' R' U R U R'

#### Subcase 9

- R' U2 F' R U R' U' R' F R2 U R' U R

#### Subcase 10

- R' U' R U' R' U R' D' R U' R' D R U2 R

#### Subcase 11

- [U] R2 D R' U2 R D' R' U' R' U R U' R' U R U2 R'

#### Subcase 12

- [U'] R U2 R D R' U' R D' R' U R' U' R U' R'
- [U'] R U2 R' U R' D' R U' R' D R U' R U' R'

## Set PLL

### PLL1: EPLL

#### Subcase 1 — Ua

- (U2) R U R' U R' U' R2 U' R' U R' U R
- M2' U M U2 M' U M2'
- R U' R U R U R U' R' U' R2

#### Subcase 2 — Ub

- R2' U R U R' U' R3 U' R' U R'
- M2' U' M U2 M' U' M2'
- R' U R' U' R3 U' R' U R U R2'

#### Subcase 3 — H

- M2' U M2' U2 M2' U M2'

#### Subcase 4 — Z

- (U) M U M2 U M2 U M U2 M2
- M' U M2' U M2' U M' U2 M2'
- M2' U M2' U M' U2 M2' U2 M'

### PLL2: CPLL

#### Subcase 1 — Aa

- x R' U R' D2 R U' R' D2 R2 x'

#### Subcase 2 — Ab

- x R2' D2 R U R' D2 R U' R x'

#### Subcase 3 — E

- x' R U' R' D R U R' D' R U R' D R U' R' D' x

### PLL3: Adjacent Swap

#### Subcase 1 — T

- R U R' U' R' F R2 U' R' U' R U R' F'

#### Subcase 2 — F

- R' U' F' R U R' U' R' F R2 U' R' U' R U R' U R

#### Subcase 3 — Ja

- x R2' F R F' R U2' r' U r U2' x'
- R' U L' U2 R U' R' U2 R L

#### Subcase 4 — Jb

- R U R' F' R U R' U' R' F R2 U' R'

#### Subcase 5 — Ra

- R U' R' U' R U R D R' U' R D' R' U2 R'
- R U R' F' R U2 R' U2 R' F R U R U2 R'

#### Subcase 6 — Rb

- (U) R2 F R U R U' R' F' R U2 R' U2 R
- R' U2 R U2 R' F R U R' U' R' F' R2

#### Subcase 7 — Ga

- R2 U R' U R' U' R U' R2 D U' R' U R D'

#### Subcase 8 — Gb

- R' U' R U D' R2 U R' U R U' R U' R2 D

#### Subcase 9 — Gc

- R2 U' R U' R U R' U R2 D' U R U' R' D

#### Subcase 10 — Gd

- R U R' U' D R2 U' R U' R' U R' U R2 D'

### PLL4: Diagonal Swap

#### Subcase 1 — V

- (U) R U' R U R' D R D' R U' D R2 U R2 D' R2
- R' U R' U' R D' R' D R' U D' R2 U' R2 D R2
- R' U R' U' y R' F' R2 U' R' U R' F R F
- R' U R U' R' f' U' R U2 R' U' R U' R' f R

#### Subcase 2 — Y

- F R U' R' U' R U R' F' R U R' U' R' F R F'

#### Subcase 3 — Na

- R U R' U R U R' F' R U R' U' R' F R2 U' R' U2 R U' R'

#### Subcase 4 — Nb

- r' D' F r U' r' F' D r2 U r' U' r' F r F'
- R' U R U' R' F' U' F R U R' F R' F' R U' R

---

*Total ZBLL algorithms: **1018***
