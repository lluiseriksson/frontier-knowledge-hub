"""Exact-Q verifier for arXiv:2612.03266 (DoctorGym selective clinical diagnostic order savings vs full chart)."""
import hashlib

def main():
    full_panel, ordered, cost_per_test = 24, 7, 150
    assert ordered <= full_panel
    saved = (full_panel - ordered) * cost_per_test
    assert full_panel * cost_per_test - ordered * cost_per_test == saved == 2550
    line = f"full_panel={full_panel} ordered={ordered} saved_cost={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
