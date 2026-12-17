import test_module

if __name__ == "__main__":
    area = test_module.calculate_rectangle_area(int(input()), int(input()))
    result = test_module.generate_numbers(5, 6)
    print(area)
    print(result)
"""

"""

import energy_calculations as ec

def main(name, time_minutes):
    time = time_minutes / 60
    energy = ec.calculate_energy(time)
    cost = ec.calculate_cost(energy)

    string = f"{name} använder {energy:.4f} kWh och detta kostar {cost:.4f} kr"
    print(string)
    # Emil använder 0.0333 kWh och detta kostar 0.0260 kr

if __name__ == "__main__":
    main("emil", 2.5)

"""

"""

from math import floor as lower, ceil, pow

print(lower(3.14))
# 3
print(ceil(3.14))
# 4
print(pow(5,2))
# 25