# Sweep #5196 — p-adic Yang-Baxter Operator (`arXiv:2611.41451`, Cycle #385)

- **Date:** 2026-12-04
- **Paper:** *Yang-Baxter Operator over the p-adic Numbers*, `arXiv:2611.41451` (`Quantum Algebra / p-adic Mathematical Physics`)
- **Contribution:** [#5051 — `contributions/2026-12-04_padic_yang_baxter/NOTE.md`](../contributions/2026-12-04_padic_yang_baxter/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5221` | **Lemma ID:** `LEM-2026-12-04-333315745`
- **Verification:** **CLEAN PASS** — Pure stdlib zero-float Q(X1,X2,X3) local gamma & 4-pt Bailey shell verifier + Q[x]/(x^8-(p-1)x^4+1) brute-force Potts Jones checks (0_1,3_1,4_1,5_1) + Q[zeta]/(zeta^4+1) TL loop-0 braids + 20 constructive Lean 4.36.0 theorems (SHA-256 `0ec1998ae864c6c34a1e2ab24460ca6017a3051474ee57703ab9637a7525921f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
V
e
r
i
f
i
e
d
 
G
a
m
m
a
_
p
(
a
)
G
a
m
m
a
_
p
(
1
-
a
)
=
1
 
a
n
d
 
r
(
a
)
+
r
(
2
-
a
)
=
1
-
p
 
i
n
 
Q
(
X
)
,
 
C
2
=
0
 
u
n
b
a
l
a
n
c
e
d
-
t
o
-
b
a
l
a
n
c
e
d
 
c
o
l
l
a
p
s
e
 
a
n
d
 
4
-
p
o
i
n
t
 
B
a
i
l
e
y
 
i
n
v
o
l
u
t
i
o
n
 
i
n
 
Q
(
X
1
,
X
2
,
X
3
)
,
 
S
6
 
C
o
x
e
t
e
r
 
R
1
2
 
R
2
3
 
R
1
2
 
=
 
R
2
3
 
R
1
2
 
R
2
3
,
 
W
u
 
(
W
1
)
-
(
W
4
)
 
a
n
d
 
b
r
u
t
e
-
f
o
r
c
e
 
P
o
t
t
s
 
s
t
a
t
e
 
s
u
m
s
 
m
a
t
c
h
i
n
g
 
V
_
{
3
_
1
}
(
t
_
p
)
=
t
_
p
+
t
_
p
^
3
-
t
_
p
^
4
,
 
V
_
{
4
_
1
}
(
t
_
p
)
=
p
^
2
-
3
p
+
1
,
 
V
_
{
5
_
1
}
 
a
c
r
o
s
s
 
p
=
2
,
3
,
5
,
7
,
1
1
,
 
p
l
u
s
 
T
a
b
l
e
 
1
 
s
c
a
l
e
d
 
r
o
o
t
s
 
a
n
d
 
l
o
o
p
=
0
 
T
e
m
p
e
r
l
e
y
-
L
i
e
b
 
c
r
o
s
s
i
n
g
 
b
r
a
i
d
s
.
