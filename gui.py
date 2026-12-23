"""Interfaz local de escritorio para Password Security Toolkit."""
import tkinter as tk
from tkinter import ttk, messagebox
from main import generate_password
from security import analyze

BG = '#101c2d'
CARD = '#1c2d42'
FG = '#f0f7fc'
ACCENT = '#38d7ae'


def main():
    root = tk.Tk()
    root.title('Password Security Toolkit 2.0')
    root.geometry('760x700')
    root.minsize(600, 620)
    root.configure(bg=BG)
    style = ttk.Style(root)
    style.theme_use('clam')
    style.configure('TFrame', background=BG)
    style.configure('TLabel', background=BG, foreground=FG, font=('Segoe UI', 10))
    style.configure('TButton', padding=8, font=('Segoe UI', 10))
    style.configure('TCheckbutton', background=BG, foreground=FG)
    style.configure('Horizontal.TProgressbar', troughcolor=CARD, background=ACCENT)

    # Pie de página independiente, anclado a la esquina inferior derecha.
    footer = tk.Label(root, text='Elaborado por Ing. Giovanni Ospina Osorio',
                      bg=BG, fg=ACCENT, font=('Segoe UI', 9, 'italic'), anchor='e')
    footer.pack(side='bottom', fill='x', padx=22, pady=(0, 9))

    frame = ttk.Frame(root, padding=22)
    frame.pack(fill='both', expand=True)
    ttk.Label(frame, text='🔐 Password Security Toolkit 2.0', font=('Segoe UI', 19, 'bold'), foreground=ACCENT).pack(anchor='w')
    ttk.Label(frame, text='Análisis orientativo y generación local de contraseñas').pack(anchor='w', pady=(3, 20))
    ttk.Label(frame, text='Contraseña a evaluar').pack(anchor='w')
    password = tk.StringVar()
    entry = ttk.Entry(frame, textvariable=password, show='*', font=('Consolas', 12))
    entry.pack(fill='x', pady=5)
    show = tk.BooleanVar()
    ttk.Checkbutton(frame, text='Mostrar contraseña', variable=show, command=lambda: entry.config(show='' if show.get() else '*')).pack(anchor='w')
    result = ttk.Label(frame, text='Puntuación: pendiente')
    result.pack(anchor='w', pady=(10, 3))
    bar = ttk.Progressbar(frame, maximum=5)
    bar.pack(fill='x')
    details = ttk.Label(frame, text='Los resultados aparecerán aquí.', justify='left', wraplength=690)
    details.pack(anchor='w', pady=8)

    def evaluate():
        if not password.get():
            messagebox.showwarning('Aviso', 'Introduce una contraseña.')
            return
        data = analyze(password.get())
        bar.configure(value=data['score'])
        result.configure(text=f"Puntuación: {data['score']}/5 | Nivel: {data['level']}")
        checks = '\n'.join(('✓ ' if passed else '✗ ') + label for label, passed in data['checks'].items())
        warnings = '\n'.join('• ' + warning for warning in data['warnings']) or 'Sin patrones básicos detectados.'
        details.configure(text=f"{checks}\n\nRecomendaciones:\n{warnings}\n\nCota teórica del alfabeto: {data['upper_bound_bits']} bits (no es entropía real).")

    ttk.Button(frame, text='Evaluar seguridad', command=evaluate).pack(anchor='w', pady=8)
    ttk.Separator(frame).pack(fill='x', pady=12)
    ttk.Label(frame, text='Generador seguro', font=('Segoe UI', 15, 'bold'), foreground=ACCENT).pack(anchor='w')
    controls = ttk.Frame(frame)
    controls.pack(fill='x', pady=8)
    length = tk.StringVar(value='24')
    count = tk.StringVar(value='3')
    ttk.Label(controls, text='Longitud (16–128):').pack(side='left')
    ttk.Spinbox(controls, from_=16, to=128, width=6, textvariable=length).pack(side='left', padx=8)
    ttk.Label(controls, text='Cantidad (1–20):').pack(side='left', padx=(12, 0))
    ttk.Spinbox(controls, from_=1, to=20, width=5, textvariable=count).pack(side='left', padx=8)
    output = tk.Text(frame, height=6, wrap='none', bg=CARD, fg=FG, insertbackground=FG, font=('Consolas', 11))
    output.pack(fill='both', expand=True, pady=10)
    actions = ttk.Frame(frame)
    actions.pack(fill='x')
    clear_job = [None]

    def generate():
        try:
            n, q = int(length.get()), int(count.get())
            if not (16 <= n <= 128 and 1 <= q <= 20):
                raise ValueError
        except ValueError:
            messagebox.showerror('Valores incorrectos', 'Longitud: 16–128; cantidad: 1–20.')
            return
        output.delete('1.0', 'end')
        output.insert('1.0', '\n'.join(generate_password(n) for _ in range(q)))

    def copy():
        text = output.get('1.0', 'end-1c')
        if not text:
            messagebox.showinfo('Sin datos', 'Genera contraseñas primero.')
            return
        if clear_job[0] is not None:
            root.after_cancel(clear_job[0])
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()
        def clear_if_same():
            try:
                if root.clipboard_get() == text:
                    root.clipboard_clear()
            except tk.TclError:
                pass
            clear_job[0] = None
        clear_job[0] = root.after(30000, clear_if_same)
        messagebox.showinfo('Copiado', 'El portapapeles se limpiará en 30 segundos mientras la aplicación siga abierta, si su contenido no cambia.')

    ttk.Button(actions, text='Generar', command=generate).pack(side='left', padx=(0, 10))
    ttk.Button(actions, text='Copiar temporalmente', command=copy).pack(side='left')
    ttk.Label(frame, text='No guardes ni compartas contraseñas reales. La puntuación es orientativa.', wraplength=680).pack(anchor='w', pady=14)
    root.mainloop()


if __name__ == '__main__':
    main()
