import numpy as np
import matplotlib.pyplot as plt
x = np.arange(0, 2 * np.pi, 0.01)
y = np.sin(x)
plt.figure(figsize=(10, 6)) # Задаем размер окна (ширина, высота)
plt.plot(x, y, label='y = sin(x)', color='blue', linewidth=2) # Рисуем линию
plt.title('График функции синуса', fontsize=16)
plt.xlabel('Значения x (от 0 до 2π)', fontsize=12)
plt.ylabel('Значения y', fontsize=12)
plt.grid(True)
plt.legend()
plt.show()