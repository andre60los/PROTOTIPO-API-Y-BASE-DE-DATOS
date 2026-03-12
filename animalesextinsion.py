from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom

# Crear estructura XML para Logisim 2.7.1
project = Element("project", {"source": "Logisim", "version": "2.7.1"})
main = SubElement(project, "circuit", {"name": "ALU_Simplificada"})

# Entradas A[3:0] y B[3:0]
for i in range(4):
    compA = SubElement(main, "comp", {"name": "Pin", "loc": f"(50,{100+i*20})"})
    SubElement(compA, "a", {"name": "facing", "val": "east"})
    SubElement(compA, "a", {"name": "label", "val": f"A{i}"})
    compB = SubElement(main, "comp", {"name": "Pin", "loc": f"(50,{220+i*20})"})
    SubElement(compB, "a", {"name": "facing", "val": "east"})
    SubElement(compB, "a", {"name": "label", "val": f"B{i}"})

# Pines de control OP[2..0]
for i in range(3):
    compOP = SubElement(main, "comp", {"name": "Pin", "loc": f"(50,{320+i*20})"})
    SubElement(compOP, "a", {"name": "facing", "val": "east"})
    SubElement(compOP, "a", {"name": "label", "val": f"OP{i}"})

# Pines de salida OUT[7:0]
for i in range(8):
    compOUT = SubElement(main, "comp", {"name": "Pin", "loc": f"(600,{150+i*20})"})
    SubElement(compOUT, "a", {"name": "facing", "val": "west"})
    SubElement(compOUT, "a", {"name": "label", "val": f"OUT{i}"})

# Bloques lógicos principales
for name, y in [("Adder", 140), ("Subtractor", 180), ("Multiplier", 220),
                ("AND Gate", 260), ("OR Gate", 300), ("XOR Gate", 340)]:
    SubElement(main, "comp", {"name": name, "loc": f"(200,{y})"})

# MUX y registro
SubElement(main, "comp", {"name": "Multiplexer", "loc": "(350,220)"})
SubElement(main, "comp", {"name": "Register", "loc": "(500,220)"})

# Convertir a XML bonito
xml_str = minidom.parseString(tostring(project)).toprettyxml(indent="  ")

# Guardar archivo .circ compatible con Logisim 2.7.1
path_271 = "/mnt/data/ALU_Simplificada_v271.circ"
with open(path_271, "w", encoding="utf-8") as f:
    f.write(xml_str)

path_271
