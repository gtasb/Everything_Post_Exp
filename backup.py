import base64

with open("Everything.zip", "rb") as zip_file:
    encoded_data = base64.b64encode(zip_file.read()).decode("utf-8")

with open("zip_data.py", "w") as output_file:
    output_file.write(f"zip_data = '''{encoded_data}'''\n")
"""     output_file.write("import base64\n")
    output_file.write("with open('extracted.zip', 'wb') as f:\n")
    output_file.write("    f.write(base64.b64decode(zip_data))\n") """