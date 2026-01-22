import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, font
import json
import os


class EditorNotas(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Editor de Notas")
        self.geometry("700x500")
        
        # Variables de estado
        self.filepath = None
        self.modified = False
        self.current_font = ("Courier", 11)
        self.api_key = None
        
        # Cargar configuración guardada
        self.cargar_config()
        
        # Crear interfaz
        self.crear_ui()
        self.crear_menu()
        
        # Detectar cambios en el texto
        self.text_area.bind("<KeyRelease>", self.marcar_cambios)
        
        # Interceptar cierre de ventana
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Actualizar título inicial
        self.actualizar_titulo()
    
    def crear_ui(self):
        """Crea la interfaz: frame con numeración + área de texto"""
        container = tk.Frame(self)
        container.pack(expand=True, fill=tk.BOTH)
        
        # Frame para líneas (opcional pero avanzado)
        self.line_numbers = tk.Text(
            container, width=4, padx=3, takefocus=0, 
            font=self.current_font, bg="#f0f0f0", fg="gray"
        )
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        self.line_numbers.config(state=tk.DISABLED)
        
        # Área de texto principal
        self.text_area = tk.Text(container, font=self.current_font)
        self.text_area.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        
        # Sincronizar scroll entre números de línea y texto
        self.text_area.bind("<MouseWheel>", self.actualizar_numeros_linea)
        self.text_area.bind("<Key>", self.actualizar_numeros_linea)
        
        # Actualizar números iniciales
        self.actualizar_numeros_linea()
    
    def actualizar_numeros_linea(self, event=None):
        """Actualiza los números de línea cuando el texto cambia"""
        self.line_numbers.config(state=tk.NORMAL)
        self.line_numbers.delete(1.0, tk.END)
        
        num_lines = int(self.text_area.index(tk.END).split('.')[0])
        for i in range(1, num_lines):
            self.line_numbers.insert(tk.END, f"{i}\n")
        
        self.line_numbers.config(state=tk.DISABLED)
    
    def marcar_cambios(self, event=None):
        """Marca que el documento ha sido modificado"""
        if not self.modified:
            self.modified = True
            self.actualizar_titulo()
        self.actualizar_numeros_linea()
    
    def actualizar_titulo(self):
        """Actualiza el título con el nombre del archivo y cambios pendientes"""
        titulo = "Editor de Notas"
        if self.filepath:
            titulo += f" - {os.path.basename(self.filepath)}"
        if self.modified:
            titulo += " *"
        self.title(titulo)
    
    def crear_menu(self):
        """Crea la barra de menú con Archivo, Editar, Ver y Herramientas"""
        menubar = tk.Menu(self)
        
        # Menú Archivo
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Abrir", command=self.abrir_archivo, accelerator="Ctrl+O")
        filemenu.add_command(label="Guardar", command=self.guardar_archivo, accelerator="Ctrl+S")
        filemenu.add_command(label="Guardar como...", command=self.guardar_como)
        filemenu.add_separator()
        filemenu.add_command(label="Salir", command=self.on_closing, accelerator="Ctrl+Q")
        menubar.add_cascade(label="Archivo", menu=filemenu)
        
        # Menú Editar
        editmenu = tk.Menu(menubar, tearoff=0)
        editmenu.add_command(label="Cortar", command=self.cortar, accelerator="Ctrl+X")
        editmenu.add_command(label="Copiar", command=self.copiar, accelerator="Ctrl+C")
        editmenu.add_command(label="Pegar", command=self.pegar, accelerator="Ctrl+V")
        editmenu.add_separator()
        editmenu.add_command(label="Seleccionar todo", command=self.seleccionar_todo, accelerator="Ctrl+A")
        menubar.add_cascade(label="Editar", menu=editmenu)
        
        # Menú Ver
        vermenu = tk.Menu(menubar, tearoff=0)
        vermenu.add_command(label="Cambiar fuente...", command=self.cambiar_fuente)
        menubar.add_cascade(label="Ver", menu=vermenu)
        
        # Menú Herramientas
        herramientas_menu = tk.Menu(menubar, tearoff=0)
        herramientas_menu.add_command(label="Ayuda con redacción (IA)", command=self.ayuda_ia)
        herramientas_menu.add_command(label="Configurar API Key", command=self.configurar_api_key)
        menubar.add_cascade(label="Herramientas", menu=herramientas_menu)
        
        self.config(menu=menubar)
        
        # Atajos de teclado
        self.bind("<Control-o>", lambda e: self.abrir_archivo())
        self.bind("<Control-s>", lambda e: self.guardar_archivo())
        self.bind("<Control-q>", lambda e: self.on_closing())
        self.bind("<Control-a>", lambda e: self.seleccionar_todo())
    
    def abrir_archivo(self):
        """Abre un archivo de texto"""
        if self.modified and not self.preguntar_guardar():
            return
        
        filepath = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if not filepath:
            return
        
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                contenido = file.read()
            self.text_area.delete(1.0, tk.END)
            self.text_area.insert(tk.END, contenido)
            self.filepath = filepath
            self.modified = False
            self.actualizar_titulo()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")
    
    def guardar_archivo(self):
        """Guarda el archivo actual o abre guardar como si es nuevo"""
        if not self.filepath:
            self.guardar_como()
        else:
            self._guardar_en_ruta(self.filepath)
    
    def guardar_como(self):
        """Abre diálogo para guardar con nuevo nombre"""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if filepath:
            self._guardar_en_ruta(filepath)
    
    def _guardar_en_ruta(self, filepath):
        """Guarda el contenido en la ruta especificada"""
        try:
            contenido = self.text_area.get(1.0, tk.END)
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(contenido)
            self.filepath = filepath
            self.modified = False
            self.actualizar_titulo()
            messagebox.showinfo("Éxito", f"Archivo guardado:\n{os.path.basename(filepath)}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")
    
    def cortar(self):
        """Corta el texto seleccionado"""
        try:
            self.text_area.event_generate("<<Cut>>")
            self.marcar_cambios()
        except:
            pass
    
    def copiar(self):
        """Copia el texto seleccionado"""
        try:
            self.text_area.event_generate("<<Copy>>")
        except:
            pass
    
    def pegar(self):
        """Pega el texto del portapapeles"""
        try:
            self.text_area.event_generate("<<Paste>>")
            self.marcar_cambios()
        except:
            pass
    
    def seleccionar_todo(self):
        """Selecciona todo el texto"""
        self.text_area.tag_add(tk.SEL, "1.0", tk.END)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)
        return "break"  # Prevenir comportamiento por defecto
    
    def cambiar_fuente(self):
        """Abre diálogo para cambiar fuente y tamaño"""
        dialog = tk.Toplevel(self)
        dialog.title("Cambiar fuente")
        dialog.geometry("300x150")
        dialog.transient(self)
        dialog.grab_set()
        
        tk.Label(dialog, text="Fuente:").grid(row=0, column=0, padx=5, pady=5)
        fuente_var = tk.StringVar(value=self.current_font[0])
        tk.OptionMenu(dialog, fuente_var, "Courier", "Arial", "Times New Roman").grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(dialog, text="Tamaño:").grid(row=1, column=0, padx=5, pady=5)
        tamaño_var = tk.StringVar(value=str(self.current_font[1]))
        tk.Spinbox(dialog, from_=8, to=20, textvariable=tamaño_var, width=5).grid(row=1, column=1, padx=5, pady=5)
        
        def aplicar():
            try:
                nueva_fuente = (fuente_var.get(), int(tamaño_var.get()))
                self.current_font = nueva_fuente
                self.text_area.config(font=nueva_fuente)
                self.line_numbers.config(font=nueva_fuente)
                dialog.destroy()
            except:
                messagebox.showerror("Error", "Ingresa un tamaño válido")
        
        tk.Button(dialog, text="Aplicar", command=aplicar).grid(row=2, column=0, columnspan=2, pady=10)
    
    def configurar_api_key(self):
        """Permite al usuario ingresar su clave API de OpenAI"""
        api_key = simpledialog.askstring(
            "Configurar API Key",
            "Ingresa tu clave API de OpenAI:\n(Se guardará localmente en config.json)",
            show="*"
        )
        if api_key:
            self.api_key = api_key
            self.guardar_config()
            messagebox.showinfo("Éxito", "Clave API guardada")
    
    def ayuda_ia(self):
        """Envía el texto a OpenAI para obtener sugerencias de redacción"""
        if not self.api_key:
            resp = messagebox.askyesno(
                "API Key no configurada",
                "¿Deseas configurar tu clave API de OpenAI ahora?"
            )
            if resp:
                self.configurar_api_key()
            return
        
        contenido = self.text_area.get(1.0, tk.END).strip()
        if not contenido:
            messagebox.showwarning("Advertencia", "El documento está vacío")
            return
        
        # Intentar importar requests (si no está disponible, sugeriremos instalarlo)
        try:
            import requests
        except ImportError:
            messagebox.showerror(
                "Módulo faltante",
                "Se requiere 'requests'.\nInstala con: pip install requests"
            )
            return
        
        messagebox.showinfo("Procesando", "Enviando texto a OpenAI...\nEsto puede tomar unos segundos")
        
        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={
                    "model": "gpt-3.5-turbo",
                    "messages": [
                        {
                            "role": "system",
                            "content": "Eres un asistente de redacción. Proporciona sugerencias para mejorar el texto: correcciones de gramática, claridad, tono y fluidez. Sé conciso."
                        },
                        {
                            "role": "user",
                            "content": contenido
                        }
                    ],
                    "max_tokens": 500
                }
            )
            
            if response.status_code == 200:
                sugerencias = response.json()["choices"][0]["message"]["content"]
                self.mostrar_sugerencias(sugerencias)
            else:
                messagebox.showerror("Error", f"Error de API: {response.status_code}\n{response.text}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo conectar con OpenAI:\n{e}")
    
    def mostrar_sugerencias(self, sugerencias):
        """Muestra las sugerencias en una ventana nueva"""
        window = tk.Toplevel(self)
        window.title("Sugerencias de IA")
        window.geometry("500x400")
        window.transient(self)
        
        text = tk.Text(window, wrap=tk.WORD, font=("Arial", 10))
        text.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        text.insert(tk.END, sugerencias)
        text.config(state=tk.DISABLED)
        
        tk.Button(window, text="Cerrar", command=window.destroy).pack(pady=5)
    
    def preguntar_guardar(self):
        """Pregunta si guardar cambios antes de continuar"""
        if not self.modified:
            return True
        
        resp = messagebox.askyesnocancel(
            "Cambios sin guardar",
            "¿Deseas guardar los cambios antes de continuar?"
        )
        if resp is True:
            self.guardar_archivo()
            return True
        elif resp is False:
            return True
        else:
            return False
    
    def on_closing(self):
        """Maneja el cierre de la ventana"""
        if self.preguntar_guardar():
            self.quit()
    
    def guardar_config(self):
        """Guarda la configuración (API key) en un archivo JSON"""
        config = {
            "api_key": self.api_key
        }
        try:
            with open("editor_config.json", "w") as f:
                json.dump(config, f)
        except:
            pass
    
    def cargar_config(self):
        """Carga la configuración desde un archivo JSON"""
        try:
            if os.path.exists("editor_config.json"):
                with open("editor_config.json", "r") as f:
                    config = json.load(f)
                    self.api_key = config.get("api_key")
        except:
            pass


if __name__ == "__main__":
    app = EditorNotas()
    app.mainloop()
