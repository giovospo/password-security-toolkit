import tkinter as tk
from tkinter import ttk, messagebox
from main import check_password, security_level, generate_password


def main():
    root = tk.Tk()
    root.title('Password Security Toolkit')
    root.geometry('640x560')
    frame = ttk.Frame(root, padding=20)
    frame.pack(fill='both', expand=True)
    ttk.Label(frame, text='Password Security Toolkit', font=('Arial', 18, 'bold')).pack(pady=10)
    password = tk.StringVar()
    ttk.Label(frame, text='Contraseña a evaluar').pack(anchor='w')
    entry = ttk.Entry(frame, textvariable=password, show='*')
    entry.pack(fill='x')
    show = tk.BooleanVar()
    ttk.Checkbutton(frame, text='Mostrar contraseña', variable=show, command=lambda: entry.config(show='' if show.get() else '*')).pack(anchor='w')
    result = ttk.Label(frame, text='Puntuación: pendiente')
    result.pack(anchor='w', pady=8)
    details = ttk.Label(frame, text='', justify='left')
    details.pack(anchor='w')

    def evaluate():
        if not password.get():
            messagebox.showwarning('Aviso', 'Introduce una contraseña.')
            return
        checks = check_password(password.get())
        score = sum(checks.values())
        result.config(text=f'Puntuación: {score}/5 | Nivel orientativo: {security_level(score)}')
        details.config(text='\n'.join(('OK: ' if ok else 'Mejorar: ') + name for name, ok in checks.items()))

    ttk.Button(frame, text='Evaluar', command=evaluate).pack(pady=8)
    ttk.Separator(frame).pack(fill='x', pady=10)
    ttk.Label(frame, text='Generador de contraseñas', font=('Arial', 14, 'bold')).pack(anchor='w')
    length = tk.StringVar(value='24')
    count = tk.StringVar(value='3')
    ttk.Label(frame, text='Longitud (16-128)').pack(anchor='w')
    ttk.Entry(frame, textvariable=length).pack(fill='x')
    ttk.Label(frame, text='Cantidad (1-20)').pack(anchor='w')
    ttk.Entry(frame, textvariable=count).pack(fill='x')
    output = tk.Text(frame, height=6, wrap='none')
    output.pack(fill='both', expand=True, pady=8)

    def generate():
        try:
            n, q = int(length.get()), int(count.get())
            if not (16 <= n <= 128 and 1 <= q <= 20):
                raise ValueError
        except ValueError:
            messagebox.showerror('Error', 'Longitud: 16-128; cantidad: 1-20.')
            return
        output.delete('1.0', 'end')
        output.insert('1.0', '\n'.join(generate_password(n) for _ in range(q)))

    def copy():
        text = output.get('1.0', 'end-1c')
        if text:
            root.clipboard_clear()
            root.clipboard_append(text)
            messagebox.showinfo('Copiado', 'Limpia el portapapeles después de usarlo.')

    ttk.Button(frame, text='Generar', command=generate).pack(side='left', padx=5)
    ttk.Button(frame, text='Copiar', command=copy).pack(side='left', padx=5)
    root.mainloop()


if __name__ == '__main__':
    main()
