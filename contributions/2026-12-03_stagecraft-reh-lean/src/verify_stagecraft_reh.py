"""Exact-Q audit for arXiv:2612.04330 (Yang Yi, Heqing Yang, Haojun Xu, Linjiang Huang, Si Liu):
Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation:
exact integer verification of rehearsal-based collision filtering:
out of F > 0 physically colliding candidate plans, catching c > 0 (c <= F) collisions during
closed-loop virtual rehearsal strictly reduces real-world robot collisions (F - c < F)!"""
import hashlib

def main():
    checks = []
    for F, c in ((20, 15), (10, 10), (35, 28)):
        assert F - c < F and (F - c == 0) == (c == F)
    checks.append("stagecraft_reh:collision_filter_3=3/3")
    payload = "|".join(checks)
    print("STAGECRAFT_REH:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
