# ZBLS Algorithms

> Curated ZBLS algorithm sheet — 305 cases, 366 algorithms.

| Category | Description | Cases |
|----------|-------------|-------|
| **VHLS** | Vertical-Horizontal Last Slot | 1, 2, 3, 4 |
| **Split** | Corner & edge split | 5, 6, 7, 8, 9, 10, 19, 20, 21, 22 |
| **Pair** | Corner & edge paired | 11, 12, 13, 14, 15, 16, 17, 18, 23, 24 |
| **Slot Corner** | Corner in slot, edge free | 25, 26, 27, 28, 29, 30 |
| **Slot Edge** | Edge in slot, corner free | 31, 32, 33, 34, 35, 36 |
| **Slot Both** | Both pieces in slot | 37, 38, 39, 40, 41 |

---

## VHLS — Vertical-Horizontal Last Slot

### Case 1

#### Orientation: FLB

- (U) R U' R'

#### Orientation: FL

- U R B U' B' R'
- U F' U' L' U' L F

#### Orientation: FB

- U F' L' U' L F
- R' U' F U R U' F'

#### Orientation: F

- U S' R U' R' S
- M U R U' R' U' M'

#### Orientation: LB

- R' F R F'

#### Orientation: L

- R' F R2 U R' U' F'
- U2 R U' R' U' R' F R F'

#### Orientation: B

- U R U R' U2' R' F R F'

#### Orientation: Dot

- (U2) F' L' U2 L F R U2 R'
- U2 R' F R F' U2 R' F R F'

### Case 2

#### Orientation: LBR

- (U') F' U F
- y U' L' U L

#### Orientation: LB

- F R' F' R

#### Orientation: LR

- (U') R U R' U F R' F' R
- d' F R U R' F'

#### Orientation: L

- U R' D' r U' r' D R

#### Orientation: BR

- (U') F' L' U L F

#### Orientation: B

- (U) R U R2' D' r U r' D R

#### Orientation: R

- U2 F' U L' U L F
- (U') F' U L' U' L U F

#### Orientation: Dot

- U' R U' R2' D' r U r' D R
- r U r' U2 M' U M

### Case 3

#### Orientation: FBR

- F' U' F
- y L' U' L

#### Orientation: FB

- U' R' F R U R U' R2 F' R

#### Orientation: FR

- (U) R U2 R' F R' F' R
- S U R U' R' S'

#### Orientation: F

- U2 R' D' r U' r' D R2 U' R' 

#### Orientation: BR

- (U) R U2 R' U' F' U F
- F' r U' r' F2 R U' R'

#### Orientation: B

- F' U' L' U' L U F

#### Orientation: R

- F' U2 L' U L F

#### Orientation: Dot

- R' F R2 U' M' U2 r' U' F'

### Case 4

#### Orientation: FLR

- R U R'

#### Orientation: FL

- (U') F' U2 F U R U' R'
- R U R2' F2 r U r' F R

#### Orientation: FR

- S R U R' U' S'

#### Orientation: F

- U F U R U' R2' F' R

#### Orientation: LR

- U2 r U' r' U' r U r' 

#### Orientation: L

- S' R U R' S

#### Orientation: R

- R U' R2' F R F' R U2' R' 

#### Orientation: Dot

- R' D' r U' r' D R2 U R'

---

## Split — Corner & edge split

### Case 5

#### Orientation: FLR

- (U') R U R' U2 R U' R'

#### Orientation: FL

- R' D' R U R' D F R F'
- U' R U R' U2 F' L' U' L F

#### Orientation: FR

- U' R U R' U2 S' R U' R' S
- y' U r' U R U' R' U' r

#### Orientation: F

- U' F R U R' U' F' R U2 R'
- U R U' R' U' R' F R F' R U R'

#### Orientation: LR

- F R' F' R U R U' R2 F R F'

#### Orientation: L

- U' R U R' U R' F R F'

#### Orientation: R

- U' r U R' U' R2 r' U2 R' 

#### Orientation: Dot

- U' r U' r' U2 r U r' R U2 R'

### Case 6

#### Orientation: FBR

- y' U R' U' R U R' U2' R

#### Orientation: FB

- U2' R' F' U' F U R2 U' R' 

#### Orientation: FR

- U R U R' F' U F U R U R'

#### Orientation: F

- U' R' F R F' R U2' R2' F R F'

#### Orientation: BR

- U' r U' R' U R U' R' U' R U' r'

#### Orientation: B

- U F' U' L' U L U' F

#### Orientation: R

- U2 F' L' U' L U2 F

#### Orientation: Dot

- U R U' R' F' L' U2 L U' F

### Case 7

#### Orientation: FBR

- (U') R U2 R' U2 R U' R'

#### Orientation: FB

- R U R' U R U' R2 F R F'

#### Orientation: FR

- R' D' R U2 R' D F R F'

#### Orientation: F

- (U) R U' R' U R' F R F' R U R'

#### Orientation: BR

- U' R U2 R' U R' F R2 U R' U' F'

#### Orientation: B

- F R' F' R U2 R U' R' U R U' R'

#### Orientation: R

- (U') R U2 R' U R' F R F'

#### Orientation: Dot

- M' U' M U2 r U' r'

### Case 8

#### Orientation: FLR

- y' U R' U2 R U2 R' U R

#### Orientation: FL

- U F R' F' R2 U2 R' U2 R U' R'

#### Orientation: FR

- r' U2 R2 U R2' U r

#### Orientation: F

- U F' U2 L' U L U' F

#### Orientation: LR

- F' U' L' U2 L U' F

#### Orientation: L

- U F R' F' R2 U2 R' U (R' F R F')

#### Orientation: R

- U' L' U' L U L F' L2 U2 L F
- F' U' L' U2 L U2 L' U L F

#### Orientation: Dot

- r U r' U' R U' M' U r'

### Case 9

#### Orientation: FLR

- U y' R' U' R U' R' U' R

#### Orientation: FL

- U r U R' U' M R U' R'

#### Orientation: FR

- U' R U' R' U F' U' F

#### Orientation: F

- U r U' r' U2' r U r' R U' R'

#### Orientation: LR

- U R U R' U' R U2 R' U' F' U F

#### Orientation: L

- F' U L' U' L U L' U L F

#### Orientation: R

- F' U L' U' L U2 F

#### Orientation: Dot

- U' R U' R' U F' U2 L' U L F

### Case 10

#### Orientation: FBR

- (U') R U R' U R U R'

#### Orientation: FB

- U2 R U' R' F U R U' R2' F' R

#### Orientation: FR

- U2' r U' R' U' R U r'

#### Orientation: F

- U F R' F' R U2 R U' R'

#### Orientation: BR

- U2 R U2 R' U' F R' F' R2 U R'

#### Orientation: B

- U' R U R' U' r U' r' U' r U r'

#### Orientation: R

- U2 R U' R' U r U' r' U' r U r'

#### Orientation: Dot

- r U' r' U' r U r' U2' R' F R F'

### Case 19

#### Orientation: FLR

- U R U2 R' U R U' R'

#### Orientation: FL

- U R' F R F' R U' R' U2 R U' R'

#### Orientation: FR

- U2 F R' F' R U R' F R F' R U' R'

#### Orientation: F

- U (F R U R' U' F') R U R'
- R U2 R2 F R2 U R' U' F'

#### Orientation: LR

- U R U2 R' U F' L' U' L F

#### Orientation: L

- U F R' F' R r U' R' U R U r'

#### Orientation: R

- U R U2 R2 F R F'

#### Orientation: Dot

- U2 R U R2' r U' M U2' r U' r'

### Case 20

#### Orientation: FBR

- y' U' R' U2 R U' R' U R

#### Orientation: FB

- U' (R U' R' U)x2 (U F R' F' R
- U2' r U' R' U R U r' F' U' F

#### Orientation: FR

- R U R' U2 R U R' U' F R' F' R

#### Orientation: F

- U' F' U' r U' r' F2
- y U' L' U2 L2 F' L' F

#### Orientation: BR

- F R' F' R2 U R' U2 R U R'

#### Orientation: B

- R' F2 R U' F U R' F2 R

#### Orientation: R

- L' U' L U L F' L' U2 F

#### Orientation: Dot

- U' R U R' U F' L' U2 L F

### Case 21

#### Orientation: FBR

- U2 R U R' U R U' R'

#### Orientation: FB

- U2 F' U' F R U R'

#### Orientation: FR

- U (R' F R F' U)x2 
- U R U' R' U2 R U' R2' F R F'

#### Orientation: F

- U F R' F' R2 U' R' U R U R'

#### Orientation: BR

- U2' R U R2' F R F'

#### Orientation: B

- r U' R' U2 R U r'

#### Orientation: R

- U2 F R U R' U' F' U' R U2 R'

#### Orientation: Dot

- U2' F' r' F2 r2 U' r' F2
- U M' U R U' r' U R U R2' F R F'

### Case 22

#### Orientation: FLR

- y' R' U R U2 R' U' R y
- U2 R' F R F' R U R' U R U' R'

#### Orientation: FL

- U' R U2 R2 F R F' R U' R'

#### Orientation: FR

- U2 F' L' U' L U' L' U' L U F 

#### Orientation: F

- U2 F' L' U' L U' F 

#### Orientation: LR

- U2' R U R' F' U' F

#### Orientation: L

- F' L' U2 L F
- r U' r' U2' r U r'

#### Orientation: R

- U2' R' F R F' R U R2' F R F'

#### Orientation: Dot

- U' F R' F' R U2' F' L' U L F

---

## Pair — Corner & edge paired

### Case 11

#### Orientation: FLB

- (y') R U2 R2 U' R2 U' R'

#### Orientation: FL

- U' R U2 R' U F' U' F

#### Orientation: FB

- (U') R U2 R2' F R U R U' R2' F' R
- R U' R' U R U' R2' F R F' R U' R'

#### Orientation: F

- R U2 R' U' F' L' U2 L F

#### Orientation: LB

- R U R' U' R U' R' F' U' F

#### Orientation: L

- F' U L' U2 L U2 F

#### Orientation: B

- F' L' U' L U' L' U L U' F

#### Orientation: Dot

- F R' F' R U' R U' R2 F R F'

### Case 12

#### Orientation: LBR

- R U' R' U R U' R' U2 R U' R'

#### Orientation: LB

- R U' R' U R U' R' U R' F R F'

#### Orientation: LR

- F' U' (L' U L U')x2 F

#### Orientation: L

- (U) F R' F' R2 U R' U2 R U' R'

#### Orientation: BR

- (U) F' U2 F U' R U R'

#### Orientation: B

- R' U2 R2 U R2 F' U F R

#### Orientation: R

- (U2) R' F2 r U r' F R2 U R' (Fat sune)

#### Orientation: Dot

- (U) F R' F' R2 U R' U R' F R F'
- (U) F' U L' U L F U R U' R'

### Case 13

#### Orientation: LBR

- U y' R' U R U' R' U' R
- R U R' U' (R' F R F')x2

#### Orientation: LB

- R U R' U R U' R' F' U' F

#### Orientation: LR

- R U R' U' R' F R F' U R U' R'

#### Orientation: L

- R' F R U2 r U' r' U2 F'

#### Orientation: BR

- M' U' R U' r' R U' R' U2 r U' r'

#### Orientation: B

- R' D' r U r' D R U R U' R'

#### Orientation: R

- M' U' R U' r' U2 r U' r'

#### Orientation: Dot

- U2 R U R D r' U r D' R' U R'

### Case 14

#### Orientation: FLB

- (U') R U' R' U R U R'

#### Orientation: FL

- U2 R U R' U R U2 R2 F R F'

#### Orientation: FB

- U' R' F R2 U R' U' R' F' R

#### Orientation: F

- U2 F R' F' R U R U' R' U R U R'

#### Orientation: LB

- R U' r' U R U R' U' M'

#### Orientation: L

- R U R' U' R' F R F' R U R'

#### Orientation: B

- (U') R U' R' U' L F' L' U' L F L'

#### Orientation: Dot

- U2 r U' r' U M' U2' R U r'

### Case 15

#### Orientation: LBR

- R' D' R U' R' D R U R U' R'
- R U R' U2 R U' R' U R U' R'

#### Orientation: LB

- U R' F R F' U R U R'
- F' U L' U L U2' F

#### Orientation: LR

- M U r U' r' U' M'

#### Orientation: L

- U2 R U' R2 F R F' U R U R'
- (U) S' R U R' S R U2 R'

#### Orientation: BR

- R U2' R' U R U R2' F R F'
- R' D' R U' R' D F R F'

#### Orientation: B

- R U R' U2 R U' R2 F R F'

#### Orientation: R

- R U2' R2' F R F' U' R U2' R'

#### Orientation: Dot

- (U) F' L' U2 L F U R U R'

### Case 16

#### Orientation: FLB

- U M' U R U' r' U' R U R'

#### Orientation: FL

- U F R' F' R2 U' R' U2 R U' R'
- U F U R U' R' F' R U R'

#### Orientation: FB

- U F R U R' U' F' U R U' R'

#### Orientation: F

- U r U' r' U2' r U r' U' R U R'

#### Orientation: LB

- R U' R' U2 F' U' F
- F' U2 L' U' L U' F

#### Orientation: L

- R U' R' U2 F' U' L' U' L U F
- U r U' r' U2 r U r' U r U' r' U' r U r'

#### Orientation: B

- U2 R U R' F' L' U2 L F

#### Orientation: Dot

- R U' R2 D' r U' r' D R2 U' R'

### Case 17

#### Orientation: FLB

- R U2 R' U' R U R'

#### Orientation: FL

- F R' F' R U F' L' U2 L U' F

#### Orientation: FB

- R U2' R' U r U' r' U' r U r'

#### Orientation: F

- U R U2 R' U' R U R' U R' F R F'

#### Orientation: LB

- R U R' U' F R' F' R2 U R'

#### Orientation: L

- R U2 R' F U R U' R2 F' R

#### Orientation: B

- R U' R' r U' R' U' R U r'

#### Orientation: Dot

- U F' L' U2 L U' F U' R U R'
- r' D' r U2' r' D r2 U' R' U2' R U r'

### Case 18

#### Orientation: LBR

- R' F R F' R U' R' U R U' R'
- y' R' U2 R U R' U' R

#### Orientation: LB

- U R U' R2' F R F' U R U' R'

#### Orientation: LR

- R U' R' F' U' F U R U' R'

#### Orientation: L

- R U R' F' L' U2 L U' F

#### Orientation: BR

- R' F R F' R U' R2' F R F'

#### Orientation: B

- R U R' U' R U2 R' F' U L' U L F

#### Orientation: R

- R U2 R' F' U' L' U L U' F

#### Orientation: Dot

- F R U R' U' F' R U2' R2 F R F'
- F R' F' R2 U' R' U R U2' R2' F R F'

### Case 23

#### Orientation: LBR

- U R U' R' U' R U' R' U R U' R'
- R U' R2' D' R U2 R' D R

#### Orientation: LB

- U R' F R F' R U R' U2 R U' R'

#### Orientation: LR

- U2 R U R' U' R U' R' U R' F R F'
- U2 R U2 R' U' R U' R2 F R F'

#### Orientation: L

- U F R' F' R U R U R'

#### Orientation: BR

- U R U' R' U' R U' R2' F R F'

#### Orientation: B

- R U R' U F R' F' R2 U R'

#### Orientation: R

- U2 r U' r' U r U r' U R U' R'

#### Orientation: Dot

- U F R' F' R U S' R U R' S

### Case 24

#### Orientation: FLB

- U' R U R2' F R F' R U' R'

#### Orientation: FL

- F' L' U L F R U R'

#### Orientation: FB

- R U' R' U r U' R' U R U r'

#### Orientation: F

- F' U L' U L F R U R'

#### Orientation: LB

- F U R U' R' F' R U' R'

#### Orientation: L

- r U R' U R U r' U' r U r'

#### Orientation: B

- U' R U R2' F R F' U' R' F R F'
- F U R U' R' F' U' R' F R F'

#### Orientation: Dot

- R U2 R' F' U2 L' U L U' F
- R U' R2 D' r U r' R U R' D R

---

## Slot Corner — Corner in slot, edge free

### Case 25

#### Orientation: FLB

- R' F' R U R U' R' F
- R' U' R' U' R' U R U R

#### Orientation: FL

- U' F' U' F U R U R'

#### Orientation: FB

- U' R' F R F' R U R'

#### Orientation: F

- U' R' F R F' R U' R2' F R F' R U2 R' 

#### Orientation: LB

- U' F' U F U R U' R'

#### Orientation: L

- U2 r U' r' R U' R' U' r U' r'
- U r U r' U R U M' U r' 

#### Orientation: B

- U' R' F R F' U2 r U' r' U' r U r' 

#### Orientation: Dot

- U R2 D r' U r D' R' U' R'
- U2 R U R' U' M' U' M U2 r U' r'

### Case 26

#### Orientation: LBR

- U2 R U R' U2 R U R' U F' U' F 

#### Orientation: LB

- U R U' R' U' F' U F

#### Orientation: LR

- U R U' R' F R' F' R

#### Orientation: L

- U R U' R' U R' D' r U' r' D R

#### Orientation: BR

- U R U R' U' F' U' F

#### Orientation: B

- U R U' R' U2 F' U L' U L F

#### Orientation: R

- U R U R' U R' D' r U' r' D R2 U' R' 

#### Orientation: Dot

- U R U R D r' U' r D' R2'

### Case 27

#### Orientation: FLB

- R U' R' U R U' R'

#### Orientation: FL

- F' U2 F R U2 R'

#### Orientation: FB

- F' U' F U2 R U' R'

#### Orientation: F

- U2 r U' r' U r U r' R U2' R'

#### Orientation: LB

- R U' R' U F' U' L' U' L F
- R' D' R U' R' D R U R' F R F' 

#### Orientation: L

- U2 R U R' U R U R2' F R F'

#### Orientation: B

- R U' R2 F R F'

#### Orientation: Dot

- U' R U' R2 r U' M U2 r U' r'

### Case 28

#### Orientation: LBR

- R U R' U' F R' F' R
- y' R' U R U' R' U R

#### Orientation: LB

- R U2 R' U F' L' U L F

#### Orientation: LR

- R U R' U F' U2 F

#### Orientation: L

- U F' L' U2 L U' F

#### Orientation: BR

- R U2 R' F' U2 F

#### Orientation: B

- U' F' L' U L U L' U L U' F

#### Orientation: R

- U2 F' U' L' U' L U' F

#### Orientation: Dot

- R U2 R' F' U L' U L F

### Case 29

#### Orientation: LBR

- R' F R F' U R U' R'

#### Orientation: LB

- R' F R F' R' F R F'

#### Orientation: LR

- U2 R U' R' F' U' F

#### Orientation: L

- U F' U L' U L U F 

#### Orientation: BR

- U' R U R' U R U R' F' U' F

#### Orientation: B

- U' R U R' U' F' L' U2 L F

#### Orientation: R

- R' F R F' U S' R U' R' S

#### Orientation: Dot

- U2 R U' R' F' U' L' U' L U F

### Case 30

#### Orientation: FLB

- R U R' U' R U R'

#### Orientation: FL

- U2 R' F R F' R U' R' U2 R U R'

#### Orientation: FB

- U2' F' U F R U R'
- R U R' F U R U' R2 F' R

#### Orientation: F

- R U r' U' R U R2 r

#### Orientation: LB

- F R' F' R F R' F' R

#### Orientation: L

- R U R' U r U' r' U' r U r'

#### Orientation: B

- U' F R' F' R2 U R'

#### Orientation: Dot

- R U R' U' R' D' r U r' D R2 U R'

---

## Slot Edge — Edge in slot, corner free

### Case 31

#### Orientation: FLB

- F' U F R U2' R'

#### Orientation: FLR

- R U2 R' U' F R' F' R

#### Orientation: FBR

- U' R' F R F' R U' R'

#### Orientation: F

- R U R' U F' L' U2 L U' F

#### Orientation: LBR

- R U' R' F' U2 F

#### Orientation: L

- F' U L' U L F R U2 R'

#### Orientation: B

- R U' R' F' U L' U L F

#### Orientation: R

- U' R' F R F' U' R' F R F'

### Case 32

#### Orientation: FLBR

- (U) (R U' R' U)x3

#### Orientation: FL

- U2 F' U L' U' L U' F

#### Orientation: FB

- U' F' U L' U2 L U' F

#### Orientation: FR

- U2 F R' F' R2 U R' U R U' R' 

#### Orientation: LB

- U' R U R' U' R U R2 F R F'

#### Orientation: LR

- U R U' R' U R U' R2 F R F'

#### Orientation: BR

- U' F R' F' R U' R U R'

#### Orientation: Dot

- U2 F R' F' R U2 r U' R' U2 R U r'

### Case 33

#### Orientation: FLBR

- (U') R U' R' U2 R U' R'

#### Orientation: FL

- U r U' r' U r U r' R U' R' 

#### Orientation: FB

- U' F' U2 L' U L U F

#### Orientation: FR

- U' F' U2 L' U2 L F

#### Orientation: LB

- U R U' R2 F R F' R U R' 

#### Orientation: LR

- U' R U' R' U2' R U R' U2' R' F R F' 
- U' R' D' F' U' F U D R

#### Orientation: BR

- U' R U' R' U R' F R F'

#### Orientation: Dot

- U' F R' F' R2 U2' R2' F R F' 

### Case 34

#### Orientation: FLBR

- U' R' D' R U R' D R
- U R' D' R U' R' D R

#### Orientation: FL

- U F' U L' U L U' F

#### Orientation: FB

- F D R U R' U' D' F'

#### Orientation: FR

- F' L' U2 L U2 F

#### Orientation: LB

- U r U R' U2 R U R' U M

#### Orientation: LR

- U R U' R' F R' F' R2 U R' 

#### Orientation: BR

- U R U R' r U' r' U' r U r' 

#### Orientation: Dot

- U R U R' U2 R' D' r U' r' D R2 U R'

### Case 35

#### Orientation: FLB

- R U R' U F' U' F

#### Orientation: FLR

- U2 R U' R' U' F' U' F

#### Orientation: FBR

- U2' R U R' F R' F' R

#### Orientation: F

- R U' R' U R' D' r U' r' D R2 U' R'

#### Orientation: LBR

- U2' R U R' y' U' R' U R

#### Orientation: L

- (U) R' D' r U r' D R2 U2' R' 

#### Orientation: B

- R' D' r U' r' D R U R U' R' 

#### Orientation: R

- U2 R U' R D r' U' r D' R2

### Case 36

#### Orientation: FLB

- U2 F' U' F U R U' R'

#### Orientation: FLR

- U2' F' U' F R' F R F'

#### Orientation: FBR

- U2' F' U F U R U R'

#### Orientation: F

- U2 R' D' r U' r' D R U' R U R'

#### Orientation: LBR

- (U) F' U' F U' R U R'

#### Orientation: L

- U F' U' F2 U R U' R2' F' R 

#### Orientation: B

- U2 R2 D r' U' r D' R2' U' R U R'
- F' U2' r' F2 r2 U' r' F U' F 

#### Orientation: R

- U2 R' F R F' r U' r' U' r U r'

---

## Slot Both — Both pieces in slot

### Case 37

#### Orientation: FLB

- U' R' F R F' R' U2' R2 U R2' U R 
- U' R' F R F' R U' R' U R U' R' U2 R U' R' 

#### Orientation: F

- U' R U' R' U F' U2 L' U L U' F

### Case 38

#### Orientation: FLBR

- R U' R' U' R U R' U2 R U' R'

#### Orientation: FL

- U R U' R' U' R U R' U R' F R F' 

#### Orientation: FB

- F R' F' R2 U2' R' U' R U R'

#### Orientation: Dot

- R U' R' U' r U' r' U2 r U r' R U2 R'

### Case 39

#### Orientation: FLBR

- R U2 R' U R U' R' U R U R'

#### Orientation: FL

- R U2' R' U R' F R2 U R' U' R' F' R

#### Orientation: FB

- R U' R' U R U2 R2 F R F'

#### Orientation: Dot

- R U2' R' r U' r' U M' U2' R U r' 

### Case 40

#### Orientation: FLB

- R U' R' d R' U' R U' R' U' R

#### Orientation: F

- r U' r' U2' r U r' R U R'

### Case 41

#### Orientation: FLB

- (U) R U' R' F' L' U L U F
- (U) R U F R U R' U' F' R'
- R U R' U' R U' R' U2 F' U' F
- R U R' U' R U' R' U2 y' R' U' R

#### Orientation: F

- (U) R U' R' F' L' U2 L F
- (U) R U' R' r U' r' U2' r U r'

### Case 42

#### Orientation: LR

- F R U R' U' F'
- f U R U' R' f'
- (U) R' F' U' F U R

#### Orientation: LB

- F U R U' R' F'
- (U2) f R U R' U' f'
- R' U' F' U F R

#### Orientation: Dot

- R U2 R2' F R F' U2' R' F R F'
- F R U R' U' S R U R' U' f'
- F R U R' U' F' f R U R' U' f'

---

*Total ZBLS algorithms: **366***
