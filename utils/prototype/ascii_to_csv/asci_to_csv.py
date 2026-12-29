import re

def convert_c4d_txt_to_csv(input_filename="region.txt", output_filename="points.csv"):

    SCALE = 700.0
    X_SHIFT = -142788.0 - 180000.0 
    Y_SHIFT = 7656999.0 + 180000.0 

    try:
        with open(input_filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Ошибка: Файл '{input_filename}' не найден!")
        return

    output_lines = ["x,y,name"]

    for line in lines:
        line_str = line.strip()
        if not line_str or line_str.startswith("Point"):
            continue
        
        clean_line = line_str.replace("cm", "").strip()
        parts = re.split(r'\s+', clean_line)
        
        if len(parts) >= 3:
            point_id = parts[0]
            try:
                raw_x = float(parts[1])
                raw_y = float(parts[2])
                
                # Фильтруем маркеры тестового BBox, чтобы они не лезли в итоговую карту
                if abs(raw_x) >= 19990 and abs(raw_y) >= 19990:
                    continue
                
                # Вычисляем финальные координаты со смещением полотна
                x = (raw_x * SCALE) + X_SHIFT
                y = (raw_y * SCALE) + Y_SHIFT
                
                output_lines.append(f"{x},{y},Point_{point_id}")
            except ValueError:
                continue

    with open(output_filename, "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))
        
    print(f"Успех! Файл идеально откалиброван. Сохранено как: '{output_filename}'")

if __name__ == "__main__":
    convert_c4d_txt_to_csv(input_filename="region.txt", output_filename="region_points.csv")
