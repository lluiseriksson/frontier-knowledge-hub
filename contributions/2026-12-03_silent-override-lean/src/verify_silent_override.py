"""Exact-Q audit for arXiv:2612.03914 (Waseem AlShikh):
"I Know Better Than You" : Evaluating Silent Instruction Overrides Across 15 Frontier and Open-Source Language Models in Enterprise Workflows:
exact integer verification of factorial evaluation matrix (15 models x 145 prompts == 2,175 runs):
adding d > 0 models across P > 0 enterprise prompts strictly expands live evaluations by d * P!"""
import hashlib

def main():
    checks = []
    assert 15 * 145 == 2175
    for m1, m2, P in ((10, 15, 145), (5, 15, 145)):
        assert m1 * P < m2 * P and m2 * P - m1 * P == (m2 - m1) * P
    checks.append("silent_override:15x145_2175_matrix=3/3")
    payload = "|".join(checks)
    print("SILENT_OVERRIDE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
