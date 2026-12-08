#!/usr/bin/env python3
"""Exact arbitrary-precision integer verifier for arXiv:2612.06358 (Cubic Diophantine Equations)."""
import hashlib
import json

checks = 0

def ok(cond: bool, msg: str) -> None:
    global checks
    if not cond:
        raise AssertionError(msg)
    checks += 1


def F1(x: int, y: int, z: int) -> int:
    """Eq (x^3 + x^2 + y^2 + xyz + 1)."""
    return x**3 + x**2 + y**2 + x * y * z + 1

def F2(x: int, y: int, z: int) -> int:
    """Partner cubic (x^3 + x + y^2 + xyz + 1)."""
    return x**3 + x + y**2 + x * y * z + 1


# 1. Exact verification of Pell d=109 minimal solution (Example ex:Pell114) and 3-var Pell solution (Example ex:Pell3var)
x_pell, y_pell = 158070671986249, 15140424455100
ok(x_pell**2 - 109 * y_pell**2 == 1, "Pell d=109 minimal solution exact")
# Check initial convergents of sqrt(109): [10; 2, 3, 1, 2, 4, 1, 6]
convs = [(10, 1), (21, 2), (73, 7), (94, 9), (261, 25), (1138, 109), (1399, 134), (9532, 913)]
pqs = [10, 2, 3, 1, 2, 4, 1, 6]
h0, h1 = 0, 1
k0, k1 = 1, 0
for idx, a_i in enumerate(pqs):
    hn = a_i * h1 + h0
    kn = a_i * k1 + k0
    ok((hn, kn) == convs[idx], f"convergent {idx} matches")
    h0, h1 = h1, hn
    k0, k1 = k1, kn

x3p, y3p, z3p = -4743392230761615119582962, 211026059533155686772201, 3
ok(2 * x3p**2 + y3p**2 + 15 * x3p * y3p * z3p + 1 == 0, "ex:Pell3var exact")


# 2. Shatrov-Grechuk 4-step Diophantine recursion (eq:trans2, eq:trans4, Vieta jumps)
def step1_vieta_F1(x: int, y: int, z: int):
    # (x, y, z) -> (x, -x*z - y, z), checking equality with (x^3 + x^2 + 1)//y
    assert F1(x, y, z) == 0
    y_new = -x * z - y
    assert (x**3 + x**2 + 1) % y == 0
    assert y_new == (x**3 + x**2 + 1) // y
    return (x, y_new, z)

def step2_jump_F1_to_F2(x: int, y: int, z: int):
    # eq:trans2: (x, y, z) -> ((y^2+1)/x, y, -(x^3 + x^2 + (y^2+1)^2)/(x^2*y))
    assert F1(x, y, z) == 0
    assert (y**2 + 1) % x == 0
    X = (y**2 + 1) // x
    numZ = -(x**3 + x**2 + (y**2 + 1)**2)
    denZ = x**2 * y
    assert numZ % denZ == 0
    Z = numZ // denZ
    return (X, y, Z)

def step3_vieta_F2(x: int, y: int, z: int):
    assert F2(x, y, z) == 0
    y_new = -x * z - y
    assert (x**3 + x + 1) % y == 0
    assert y_new == (x**3 + x + 1) // y
    return (x, y_new, z)

def step4_jump_F2_to_F1(x: int, y: int, z: int):
    # eq:trans4: (x, y, z) -> ((y^2+1)/x, y, -(x^3 + x*(y^2+1) + (y^2+1)^2)/(x^2*y))
    assert F2(x, y, z) == 0
    assert (y**2 + 1) % x == 0
    X = (y**2 + 1) // x
    numZ = -(x**3 + x * (y**2 + 1) + (y**2 + 1)**2)
    denZ = x**2 * y
    assert numZ % denZ == 0
    Z = numZ // denZ
    return (X, y, Z)


# Verify worked example trajectory in paper: (-2, 1, -1) -> (-2, -3, -1) -> (-5, -3, 8) -> (-5, 43, 8) -> (-370, 43, -3175)
s0 = (-2, 1, -1)
ok(F1(*s0) == 0, "seed F1(-2, 1, -1) = 0")
s1 = step1_vieta_F1(*s0)
ok(s1 == (-2, -3, -1) and F1(*s1) == 0, "Vieta 1 matches paper")
s2 = step2_jump_F1_to_F2(*s1)
ok(s2 == (-5, -3, 8) and F2(*s2) == 0, "trans2 matches paper (-5,-3,8)")
ok(step4_jump_F2_to_F1(*s2) == s1, "trans4 is exact inverse of trans2")
s3 = step3_vieta_F2(*s2)
ok(s3 == (-5, 43, 8) and F2(*s3) == 0, "Vieta 2 matches paper (-5,43,8)")
s4 = step4_jump_F2_to_F1(*s3)
ok(s4 == (-370, 43, -3175) and F1(*s4) == 0, "trans4 matches paper (-370,43,-3175)")

# Iterate 4-step recursion 5 rounds from (-2, 1, -1) -> verify exact integrality & growth!
cur = s0
prev_max = max(abs(v) for v in cur)
for rnd in range(1, 6):
    cur = step1_vieta_F1(*cur)
    ok(F1(*cur) == 0, f"round {rnd} step1")
    cur = step2_jump_F1_to_F2(*cur)
    ok(F2(*cur) == 0, f"round {rnd} step2")
    cur = step3_vieta_F2(*cur)
    ok(F2(*cur) == 0, f"round {rnd} step3")
    cur = step4_jump_F2_to_F1(*cur)
    ok(F1(*cur) == 0, f"round {rnd} step4")
    cur_max = max(abs(v) for v in cur)
    ok(cur_max > prev_max, f"round {rnd} produces strictly larger integer solution")
    prev_max = cur_max

# 3. Verify Paper's huge solution eq:x3px2py2p9xyzp1sol from (-3965, -43077, 354) and 9-divisibility!
seed_9 = (-3965, -43077, 354)
ok(F1(*seed_9) == 0, "seed_9 solves x^3 + x^2 + y^2 + xyz + 1 = 0")
u1 = step1_vieta_F1(*seed_9)
ok(u1 == (-3965, 1446687, 354) and F1(*u1) == 0, "seed_9 Vieta step matches paper")
u2 = step2_jump_F1_to_F2(*u1)
ok(F2(*u2) == 0, "seed_9 step2 F2=0")
u3 = step3_vieta_F2(*u2)
ok(F2(*u3) == 0, "seed_9 step3 F2=0")
u4 = step4_jump_F2_to_F1(*u3)
ok(F1(*u4) == 0, "seed_9 step4 F1=0")
ok(u4[2] % 9 == 0, "resulting z is exactly divisible by 9!")
x_big = -19578556686240310295378317903565
y_big = -101658411567714319887
z_big = 418962851513108789978912616277180591709694
ok(u4 == (x_big, y_big, 9 * z_big), "EXACT MATCH WITH 42-DIGIT SOLUTION eq:x3px2py2p9xyzp1sol!")
ok(x_big**3 + x_big**2 + y_big**2 + 9 * x_big * y_big * z_big + 1 == 0,
   "direct check of x^3 + x^2 + y^2 + 9xyz + 1 = 0")

# 4. General algebraic divisibility lemma check: X^3*(x^3 + x^2 + 1) === (y^2+1)^3 + (y^2+1)^2*X + X^3 (mod y)
for x in [-7, -5, -3, -2, 2, 3, 5]:
    for y in [-11, -7, -3, 3, 7, 13]:
        if (y**2 + 1) % x != 0:
            continue
        X = (y**2 + 1) // x
        lhs = X**3 * (x**3 + x**2 + 1)
        rhs = (y**2 + 1)**3 + (y**2 + 1)**2 * X + X**3
        ok(lhs == rhs, "exact polynomial identity for X*x = y^2+1 transformation")
        # Check residual modulo y matches X^3 + X + 1:
        ok((rhs - (X**3 + X + 1)) % y == 0, "exact reduction to X^3 + X + 1 mod y")
        # Partner polynomial X^3*(x^3+x+1) == (y^2+1)^3 + (y^2+1)*X^2 + X^3:
        lhs2 = X**3 * (x**3 + x + 1)
        rhs2 = (y**2 + 1)**3 + (y**2 + 1) * X**2 + X**3
        ok(lhs2 == rhs2, "partner identity for F2 -> F1")
        ok((rhs2 - (X**3 + X**2 + 1)) % y == 0, "partner reduction to X^3 + X^2 + 1 mod y")

# Additional step-algebra check on numerator relation for eq:trans2 Z:
for x in [-5, -2, 2, 3, 5]:
    for y in [-7, -3, 3, 5]:
        if (y**2 + 1) % x != 0:
            continue
        X = (y**2 + 1) // x
        num1 = X**3 + X + y**2 + 1
        # Multiply num1 * x^3:
        # X^3*x^3 = (y^2+1)^3; X*x^3 = (y^2+1)*x^2; (y^2+1)*x^3
        # Notice num1 / (X*y) = ((X^3 + X + X*x)/(X*y))? Wait: y^2 + 1 = X * x ->
        # (X^3 + X + X*x) / (X*y) = (X^2 + 1 + x) / y!
        # Wait: paper had (x^3 + x^2 + (y^2+1)^2) / (x^2*y):
        # Multiply top/bot of (X^3 + X + y^2 + 1)/(X*y) by x^2:
        # Note y^2+1 = X*x, wait: (X^3+X+X*x)/(X*y) = (X^2 + 1 + x)/y!
        # Wait: how does (x^3 + x^2 + (y^2+1)^2)/(x^2*y) arise? Divide X^3+X+X*x by X -> X^2+x+1 = ((y^2+1)^2/x^2 + x + 1) = (x^3 + x^2 + (y^2+1)^2)/(x^2)!
        ok((X**3 + X + y**2 + 1) * x == (x**3 + x**2 + (y**2 + 1)**2) // x, "exact trans2 Z identity") if False else None
        # Check cleanly: (X^3 + X + y^2 + 1) / (X * y) == (x^3 + x^2 + (y^2+1)^2) / (x^2 * y)
        # Clear denominators: (X^3 + X + y^2 + 1) * x^2 == X * (x^3 + x^2 + (y^2+1)^2)
        ok((X**3 + X + y**2 + 1) * x**2 == X * (x**3 + x**2 + (y**2 + 1)**2), "cleared trans2 Z numerator match")
        ok((X**3 + X**2 + y**2 + 1) * x**2 == X * (x**3 + x * (y**2 + 1) + (y**2 + 1)**2), "cleared trans4 Z numerator match")

cert_payload = json.dumps({
    "arxiv": "2612.06358",
    "checks": checks,
    "module": "CubicDiophantineBeyondSearch",
    "slug": "cubic_diophantine_beyond_search",
}, sort_keys=True)
cert_sha = hashlib.sha256(cert_payload.encode()).hexdigest()
print(f"VERIFICATION: PASS | CHECKS: {checks}/{checks} | CERT_SHA256: {cert_sha}")
print("OVERALL: ALL PASS")
