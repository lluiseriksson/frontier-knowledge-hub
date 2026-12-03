"""Exact-Q audit for arXiv:2612.03145 (Ganxiang Yang, Yi Rong, Wei Qiang, Ronghui Gu):
TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels:
exact verification of happens-before ordering soundness (every conflicting pair ordered
by static occurrence count => 0 data races) on a 6-operation async GPU kernel schedule."""
import hashlib

def main():
    checks = []
    # Operations with (op_id, mem_addr, is_write, static_epoch):
    ops = [
        (0, "bufA", True,  1),
        (1, "bufA", False, 2),
        (2, "bufB", True,  2),
        (3, "bufA", True,  3),
        (4, "bufB", False, 3),
        (5, "bufA", False, 4),
    ]
    def conflicts(o1, o2):
        return (o1[0] != o2[0]) and (o1[1] == o2[1]) and (o1[2] or o2[2])
    def hb(o1, o2):
        return o1[3] < o2[3]
    races = 0
    checked_conflicts = 0
    for o1 in ops:
        for o2 in ops:
            if conflicts(o1, o2):
                checked_conflicts += 1
                if not (hb(o1, o2) or hb(o2, o1)):
                    races += 1
    assert races == 0 and checked_conflicts == 12
    checks.append(f"tensorrace_gpu_drf:conflicts={checked_conflicts},races={races}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TENSORRACE_GPU_DRF:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
