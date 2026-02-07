import os
import re

input_file = "assets/vx300s.urdf"
output_file = "assets/vx300s_clean.urdf"

# 1. Define standard Xacro replacements
replacements = {
    "$(arg robot_name)": "vx300s",
    "$(arg base_link_frame)": "base_link",
    "$(arg use_world_frame)": "true",
    "$(arg external_urdf_loc)": "",
    "$(arg mode)": "simulation",
    "pi_offset": "0.00001" # Standard offset for Trossen files to prevent locking
}

# 2. Define Math Replacements (Calculated values)
# We replace the text formulas with their float result
math_replacements = {
    "${pi}": "3.14159265359",
    "${-pi}": "-3.14159265359",
    "${pi/2}": "1.57079632679",
    "${-pi/2}": "-1.57079632679",
    "${-pi + pi_offset}": "-3.14158",  # The specific error you saw
    "${pi - pi_offset}": "3.14158",
    "${0.0 + pi_offset}": "0.00001",
    "${0.0 - pi_offset}": "-0.00001"
}

def clean_file():
    if not os.path.exists(input_file):
        print(f"❌ Error: Cannot find {input_file}")
        return

    with open(input_file, 'r') as f:
        content = f.read()

    # Pass 1: Simple string replacements
    for bad, good in replacements.items():
        content = content.replace(bad, good)

    # Pass 2: Math replacements
    for math_expr, value in math_replacements.items():
        content = content.replace(math_expr, value)
        
    # Pass 3: Catch-all for any remaining ${} expressions (Dangerous but effective)
    # This regex tries to find any remaining ${...} and warns you
    leftovers = re.findall(r"\$\{.*?\}", content)
    if leftovers:
        print("⚠️  Warning: The cleaner missed these expressions:")
        for l in leftovers:
            print(f"   {l}")
        print("   (Attempting to proceed anyway...)")

    with open(output_file, 'w') as f:
        f.write(content)
    
    print(f"✅ Created cleaned URDF: {output_file}")
    print("   Math formulas have been baked into numbers.")

if __name__ == "__main__":
    clean_file()