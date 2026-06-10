def logic_gate_simulator(In1, In2):
    return {
        "AND":  In1 & In2,
        "OR":   In1 | In2,
        "NOT1": 1 - In1,
        "NOT2": 1 - In2,
        "NAND": 1 - (In1 & In2),
        "NOR":  1 - (In1 | In2),
        "XOR":  In1 ^ In2,
        "XNOR": 1 - (In1 ^ In2),
    }

print("In1 | In2 | AND | OR | NOT1 | NOT2 | NAND | NOR | XOR | XNOR")
print("-" * 60)

for In1 in [0, 1]:
    for In2 in [0, 1]:
        r = logic_gate_simulator(In1, In2)
        print(f" {In1}  |  {In2}  |  {r['AND']}  | {r['OR']}  |"
              f"  {r['NOT1']}   |  {r['NOT2']}   |  {r['NAND']}   |"
              f"  {r['NOR']}  |  {r['XOR']}  |   {r['XNOR']}")

#Simulate a half adder (Sum and Carry):
def half_adder(In1, In2):
    Sum = In1 ^ In2  # XOR for Sum
    Carry = In1 & In2  # AND for Carry
    return Sum, Carry
print("\nHalf Adder Simulation:")
print("In1 | In2 | Sum | Carry")
print("-" * 23)
for In1 in [0, 1]:
    for In2 in [0, 1]:
        Sum, Carry = half_adder(In1, In2)
        print(f" {In1}  |  {In2}  |  {Sum}  |  {Carry}")



