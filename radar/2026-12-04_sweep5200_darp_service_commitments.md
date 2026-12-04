# Sweep #5200 — DARP Service Commitments (`arXiv:2612.05624`, Cycle #389)

- **Date:** 2026-12-04
- **Paper:** *Service Commitments in Dial-a-Ride Problems with Stochastic Demand*, `arXiv:2612.05624` (`Operations Research / Combinatorial Optimization`)
- **Contribution:** [#5055 — `contributions/2026-12-04_darp_service_commitments/NOTE.md`](../contributions/2026-12-04_darp_service_commitments/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5225` | **Lemma ID:** `LEM-2026-12-04-333315749`
- **Verification:** **CLEAN PASS** — Pure stdlib zero-float Fraction #Knapsack-to-DARP-SC #P-hardness Vandermonde reduction, event-graph builder + App A.2 propagation, McCormick realisation tree, & 3-request pooling optimality verifier + 20 constructive Lean 4.36.0 theorems (SHA-256 `649c4e95b3eba2a04632d07f71b5de077d6849aafc2cc2e7b2379fbec83c4f33`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
V
e
r
i
f
i
e
d
 
A
p
p
 
A
.
1
 
T
u
r
i
n
g
 
#
P
-
h
a
r
d
n
e
s
s
 
r
e
d
u
c
t
i
o
n
 
f
r
o
m
 
#
K
n
a
p
s
a
c
k
 
a
c
r
o
s
s
 
e
x
p
l
i
c
i
t
 
i
n
s
t
a
n
c
e
s
 
(
e
x
a
c
t
 
m
e
t
r
i
c
 
t
r
i
a
n
g
l
e
 
i
n
e
q
u
a
l
i
t
y
,
 
E
q
 
c
o
m
p
l
e
x
i
t
y
C
a
s
e
s
,
 
a
n
d
 
V
a
n
d
e
r
m
o
n
d
e
 
G
a
u
s
s
i
a
n
 
e
l
i
m
i
n
a
t
i
o
n
 
r
e
c
o
n
s
t
r
u
c
t
i
n
g
 
N
_
k
(
L
)
 
c
l
e
a
n
l
y
)
;
 
e
x
a
c
t
 
M
c
C
o
r
m
i
c
k
 
b
i
n
a
r
y
 
r
e
a
l
i
s
a
t
i
o
n
 
t
r
e
e
 
r
e
c
u
r
s
i
o
n
 
m
a
t
c
h
i
n
g
 
p
r
o
d
u
c
t
 
p
r
o
b
s
;
 
c
a
p
a
c
i
t
y
-
Q
 
e
v
e
n
t
 
g
r
a
p
h
 
&
 
A
p
p
 
A
.
2
 
i
t
e
r
a
t
i
v
e
 
w
i
n
d
o
w
 
p
r
u
n
i
n
g
;
 
3
-
r
e
q
u
e
s
t
 
M
a
n
h
a
t
t
a
n
 
D
A
R
P
-
S
C
 
s
e
a
r
c
h
;
 
a
n
d
 
T
a
b
l
e
 
t
a
b
:
e
x
a
c
t
s
i
z
e
 
2
^
n
-
1
 
s
u
b
p
r
o
b
l
e
m
 
c
o
u
n
t
s
.
