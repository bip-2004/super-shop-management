import json
import os
import copy
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import ttk, messagebox

# Data Files
USERS_FILE = "users.json"
PRODUCTS_FILE = "products.json"
SALES_FILE = "sales.json"
CUSTOMERS_FILE = "customers.json"


class SuperShopGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Super Shop Management System")
        self.root.geometry("1150x700")
        self.root.minsize(950, 600)

        # Style Configuration
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Modern Color Palette
        self.COLOR_BG = "#0f172a"        # Dark Navy Header
        self.COLOR_SIDEBAR = "#1e293b"   # Slate Sidebar
        self.COLOR_MAIN = "#f1f5f9"      # Soft Gray Content Background
        self.COLOR_CARD_BG = "#ffffff"  # White Card Background
        self.COLOR_PRIMARY = "#0284c7"  # Vibrant Blue
        self.COLOR_SUCCESS = "#10b981"  # Emerald Green
        self.COLOR_DANGER = "#ef4444"   # Soft Red
        self.COLOR_WARNING = "#f59e0b"  # Amber Yellow
        self.COLOR_PURPLE = "#8b5cf6"   # Indigo Purple
        self.COLOR_TEXT_DARK = "#0f172a"# Dark Text
        self.COLOR_BORDER = "#cbd5e1"   # Border Gray

        # Box & Entry Highlight Colors
        self.BOX_BG = "#f8fafc"
        self.BOX_FOCUS_BG = "#ffffff"
        self.BOX_BORDER = "#94a3b8"
        self.BOX_FOCUS_BORDER = "#0284c7"

        # Login Specific Colors
        self.LOGIN_BG = "#0f172a"
        self.LOGIN_CARD = "#1e293b"
        self.LOGIN_CYAN = "#06b6d4"

        # Load Data
        self.users = self.load_data(USERS_FILE, self.get_default_users())
        self.products = self.load_data(PRODUCTS_FILE, {})
        self.sales = self.load_data(SALES_FILE, [])
        self.customers = self.load_data(CUSTOMERS_FILE, {})

        self.current_user = None
        self.cart = []
        self.show_password = False

        # Configure Global Treeview Styles
        self.configure_styles()

        # Start with Login Screen
        self.show_login_screen()

    def configure_styles(self):
        self.style.configure(
            "Custom.Treeview",
            background="#ffffff",
            foreground="#1e293b",
            rowheight=32,
            fieldbackground="#ffffff",
            font=("Segoe UI", 9)
        )
        self.style.configure(
            "Custom.Treeview.Heading",
            background="#0f172a",
            foreground="#ffffff",
            font=("Segoe UI", 10, "bold"),
            padding=6
        )
        self.style.map("Custom.Treeview", background=[("selected", "#0284c7")], foreground=[("selected", "#ffffff")])

    def create_styled_entry(self, parent, width=None, show=None):
        frame = tk.Frame(parent, bg=self.BOX_BORDER, bd=1)

        entry_kwargs = {
            "master": frame,
            "font": ("Segoe UI", 10),
            "bg": self.BOX_BG,
            "fg": "#0f172a",
            "bd": 0,
            "relief": "flat",
            "insertbackground": "#0284c7",
            "highlightthickness": 3,
            "highlightbackground": self.BOX_BG,
            "highlightcolor": self.BOX_BG
        }
        if width:
            entry_kwargs["width"] = width
        if show:
            entry_kwargs["show"] = show

        entry = tk.Entry(**entry_kwargs)
        entry.pack(fill="both", expand=True, ipady=3, padx=1, pady=1)

        def on_focus_in(e):
            frame.config(bg=self.BOX_FOCUS_BORDER)
            entry.config(bg=self.BOX_FOCUS_BG)

        def on_focus_out(e):
            frame.config(bg=self.BOX_BORDER)
            entry.config(bg=self.BOX_BG)

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

        return frame, entry

    # ==================== DATA PERSISTENCE ====================
    def get_default_users(self):
        return {
            "admin": {"password": "1234", "role": "Admin", "name": "System Admin"},
            "cashier": {"password": "1234", "role": "Cashier", "name": "John Cashier"},
            "manager": {"password": "1234", "role": "Inventory Manager", "name": "Mr. Manager"}
        }

    def load_data(self, filename, default_value):
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return default_value
        return default_value

    def save_data(self, filename, data):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    # ==================== LOGIN SCREEN ====================
    def show_login_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.configure(bg=self.LOGIN_BG)
        self.show_password = False

        card_frame = tk.Frame(
            self.root,
            bg=self.LOGIN_CARD,
            padx=45,
            pady=40,
            bd=0,
            highlightbackground=self.LOGIN_CYAN,
            highlightthickness=2
        )
        card_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            card_frame,
            text="🛒 SUPER SHOP",
            font=("Segoe UI", 20, "bold"),
            bg=self.LOGIN_CARD,
            fg=self.LOGIN_CYAN
        ).pack(pady=(0, 2))

        tk.Label(
            card_frame,
            text="Sign in to access sales, inventory & reports",
            font=("Segoe UI", 9),
            bg=self.LOGIN_CARD,
            fg="#94a3b8"
        ).pack(pady=(0, 22))

        tk.Label(
            card_frame,
            text="Username",
            font=("Segoe UI", 10, "bold"),
            bg=self.LOGIN_CARD,
            fg="#f8fafc"
        ).pack(anchor="w", pady=(0, 4))

        u_frame, self.entry_username = self.create_styled_entry(card_frame)
        u_frame.pack(fill="x", pady=(0, 15))
        self.entry_username.insert(0, "admin")

        tk.Label(
            card_frame,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            bg=self.LOGIN_CARD,
            fg="#f8fafc"
        ).pack(anchor="w", pady=(0, 4))

        pass_container = tk.Frame(card_frame, bg=self.LOGIN_CARD)
        pass_container.pack(fill="x", pady=(0, 20))

        p_frame, self.entry_password = self.create_styled_entry(pass_container, show="•")
        p_frame.pack(side="left", fill="x", expand=True)
        self.entry_password.insert(0, "1234")

        self.btn_toggle = tk.Button(
            pass_container,
            text="👁",
            font=("Segoe UI", 10),
            bg=self.LOGIN_CARD,
            fg="#94a3b8",
            activebackground=self.LOGIN_CARD,
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=self.toggle_password
        )
        self.btn_toggle.pack(side="right", padx=(8, 0))

        btn_login = tk.Button(
            card_frame,
            text="LOG IN TO DASHBOARD",
            font=("Segoe UI", 10, "bold"),
            bg=self.LOGIN_CYAN,
            fg=self.LOGIN_BG,
            activebackground="#0891b2",
            activeforeground="white",
            bd=0,
            width=24,
            command=self.handle_login,
            cursor="hand2",
            relief="flat"
        )
        btn_login.pack(ipady=8, pady=(5, 0))

        btn_login.bind("<Enter>", lambda e: btn_login.config(bg="#0891b2", fg="white"))
        btn_login.bind("<Leave>", lambda e: btn_login.config(bg=self.LOGIN_CYAN, fg=self.LOGIN_BG))

    def toggle_password(self):
        if self.show_password:
            self.entry_password.config(show="•")
            self.btn_toggle.config(fg="#94a3b8")
            self.show_password = False
        else:
            self.entry_password.config(show="")
            self.btn_toggle.config(fg=self.LOGIN_CYAN)
            self.show_password = True

    def handle_login(self):
        username = self.entry_username.get().strip().lower()
        password = self.entry_password.get().strip()

        if username in self.users and self.users[username]["password"] == password:
            self.current_user = self.users[username]
            self.current_user["username"] = username
            self.build_main_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password!")

    # ==================== MAIN DASHBOARD ====================
    def build_main_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        header = tk.Frame(self.root, bg=self.COLOR_BG, height=55)
        header.pack(side="top", fill="x")

        tk.Label(header, text="✨ SUPER SHOP MANAGEMENT", font=("Segoe UI", 13, "bold"), fg="#06b6d4", bg=self.COLOR_BG,
                 padx=20).pack(side="left")

        user_info = f"👤 {self.current_user['name']} ({self.current_user['role']})"
        tk.Label(header, text=user_info, font=("Segoe UI", 10, "bold"), fg="#e2e8f0", bg=self.COLOR_BG, padx=15).pack(
            side="right")

        btn_logout = tk.Button(header, text="Logout", bg=self.COLOR_DANGER, fg="white", font=("Segoe UI", 9, "bold"),
                               command=self.show_login_screen, cursor="hand2", relief="flat", padx=12, pady=4)
        btn_logout.pack(side="right", padx=10, pady=10)

        container = tk.Frame(self.root, bg=self.COLOR_MAIN)
        container.pack(side="bottom", fill="both", expand=True)

        sidebar = tk.Frame(container, bg=self.COLOR_SIDEBAR, width=220)
        sidebar.pack(side="left", fill="y")

        self.content_area = tk.Frame(container, bg=self.COLOR_MAIN, padx=20, pady=20)
        self.content_area.pack(side="right", fill="both", expand=True)

        role = self.current_user["role"]

        if role in ["Admin", "Cashier"]:
            self.add_nav_button(sidebar, "🏷️  Products Selection", self.show_products_select_view)
            self.add_nav_button(sidebar, "💳  Checkout Cart", self.show_checkout_cart_view)
        if role in ["Admin", "Inventory Manager"]:
            self.add_nav_button(sidebar, "📦  Inventory Management", self.show_inventory_view)
        if role == "Admin":
            self.add_nav_button(sidebar, "📊  Reports & Analytics", self.show_reports_view)
            self.add_nav_button(sidebar, "👥  User Management", self.show_users_view)
        self.add_nav_button(sidebar, "🤝  Customers", self.show_customers_view)

        if role in ["Admin", "Cashier"]:
            self.show_products_select_view()
        else:
            self.show_inventory_view()

    def add_nav_button(self, sidebar, text, command):
        btn = tk.Button(sidebar, text=text, font=("Segoe UI", 10, "bold"), bg=self.COLOR_SIDEBAR, fg="#94a3b8",
                        bd=0, anchor="w", padx=20, pady=12, command=command, cursor="hand2",
                        activebackground="#334155", activeforeground="white", relief="flat")
        btn.pack(fill="x")
        btn.bind("<Enter>", lambda e: btn.config(bg="#334155", fg="white"))
        btn.bind("<Leave>", lambda e: btn.config(bg=self.COLOR_SIDEBAR, fg="#94a3b8"))

    def clear_content_area(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()

    # ==================== 1. PRODUCTS SELECTION & SEARCH VIEW ====================
    def show_products_select_view(self):
        self.clear_content_area()

        top_bar = tk.Frame(self.content_area, bg=self.COLOR_MAIN)
        top_bar.pack(fill="x", pady=(0, 15))

        tk.Label(top_bar, text="🏷️ Product Selection", font=("Segoe UI", 16, "bold"),
                 bg=self.COLOR_MAIN, fg=self.COLOR_TEXT_DARK).pack(side="left")

        cart_count = sum(item["qty"] for item in self.cart)
        btn_go_cart = tk.Button(
            top_bar, text=f"🛒 View Cart & Checkout ({cart_count})", font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_PRIMARY, fg="white", bd=0, padx=15, pady=6, cursor="hand2", relief="flat",
            command=self.show_checkout_cart_view
        )
        btn_go_cart.pack(side="right")

        # Search Bar Card
        search_card = tk.Frame(self.content_area, bg=self.COLOR_CARD_BG, padx=15, pady=12, bd=1, relief="solid",
                               highlightbackground=self.COLOR_BORDER)
        search_card.pack(fill="x", pady=(0, 15))

        tk.Label(search_card, text="🔎 Search Product:", font=("Segoe UI", 10, "bold"), bg=self.COLOR_CARD_BG,
                 fg="#475569").pack(side="left", padx=(0, 10))

        s_box, self.pos_search_entry = self.create_styled_entry(search_card)
        s_box.pack(side="left", fill="x", expand=True, padx=(0, 10))

        # Real-time search filter binding
        self.pos_search_entry.bind("<KeyRelease>", lambda event: self.filter_products_view())

        btn_search = tk.Button(search_card, text="Search", bg=self.COLOR_PRIMARY, fg="white",
                               font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2",
                               padx=12, pady=4, command=self.filter_products_view)
        btn_search.pack(side="left", padx=(0, 8))

        btn_add = tk.Button(search_card, text="➕ Add to Cart", bg=self.COLOR_SUCCESS, fg="white",
                            font=("Segoe UI", 9, "bold"),
                            relief="flat", cursor="hand2", padx=16, pady=4, command=self.add_selected_to_cart)
        btn_add.pack(side="left")

        # Table Frame
        tree_frame = tk.Frame(self.content_area, bg="white", bd=1, relief="solid",
                              highlightbackground=self.COLOR_BORDER)
        tree_frame.pack(fill="both", expand=True)

        self.pos_prod_tree = ttk.Treeview(tree_frame, columns=("ID", "Name", "Category", "Price", "Stock"),
                                          show="headings", style="Custom.Treeview")
        for col in ("ID", "Name", "Category", "Price", "Stock"):
            self.pos_prod_tree.heading(col, text=col)
            self.pos_prod_tree.column(col, anchor="center" if col in ["ID", "Stock"] else "w", width=140)
        self.pos_prod_tree.pack(fill="both", expand=True)

        self.pos_prod_tree.tag_configure("odd", background="#f8fafc")
        self.pos_prod_tree.tag_configure("even", background="#ffffff")

        # Load initial products list
        self.filter_products_view()

    def filter_products_view(self):
        """Dynamic product filter function for ID, Name, or Category"""
        query = self.pos_search_entry.get().strip().lower()

        # Clear existing rows
        for item in self.pos_prod_tree.get_children():
            self.pos_prod_tree.delete(item)

        idx = 0
        for pid, pinfo in self.products.items():
            name = str(pinfo.get("name", "")).lower()
            cat = str(pinfo.get("category", "")).lower()
            p_id = str(pid).lower()

            # Check search match
            if not query or query in p_id or query in name or query in cat:
                row_tag = "even" if idx % 2 == 0 else "odd"
                self.pos_prod_tree.insert(
                    "", "end",
                    values=(pid, pinfo["name"], pinfo.get("category", "General"),
                            f"{pinfo['sell_price']:.2f} BDT", pinfo["stock"]),
                    tags=(row_tag,)
                )
                idx += 1

    def add_selected_to_cart(self):
        query = self.pos_search_entry.get().strip()
        selected_item = self.pos_prod_tree.selection()

        p_id = None
        if selected_item:
            p_id = self.pos_prod_tree.item(selected_item[0])["values"][0]
        elif query:
            if query in self.products:
                p_id = query
            else:
                for pid, info in self.products.items():
                    if info["name"].lower() == query.lower():
                        p_id = pid
                        break

        if not p_id or str(p_id) not in self.products:
            messagebox.showwarning("Select Product", "Please select a product from table or enter a valid ID/Name!")
            return

        item = self.products[str(p_id)]
        if item["stock"] <= 0:
            messagebox.showerror("Out of Stock", "This product is out of stock!")
            return

        for c in self.cart:
            if c["id"] == str(p_id):
                if c["qty"] + 1 > item["stock"]:
                    messagebox.showerror("Stock Limit", "Stock limit reached!")
                    return
                c["qty"] += 1
                c["total"] = c["qty"] * c["sell_price"]
                messagebox.showinfo("Cart Updated", f"Added another '{item['name']}' to cart!")
                self.show_products_select_view()
                return

        self.cart.append({
            "id": str(p_id), "name": item["name"], "qty": 1,
            "sell_price": item["sell_price"], "buy_price": item["buy_price"], "total": item["sell_price"]
        })
        messagebox.showinfo("Added to Cart", f"'{item['name']}' added to cart successfully!")
        self.show_products_select_view()

    # ==================== 2. SEPARATE CHECKOUT CART PAGE ====================
    def show_checkout_cart_view(self):
        self.clear_content_area()

        tk.Label(self.content_area, text="💳 Checkout & Billing Dashboard", font=("Segoe UI", 16, "bold"),
                 bg=self.COLOR_MAIN, fg=self.COLOR_TEXT_DARK).pack(anchor="w", pady=(0, 15))

        if not self.cart:
            empty_card = tk.Frame(self.content_area, bg=self.COLOR_CARD_BG, padx=40, pady=50, bd=1, relief="solid",
                                  highlightbackground=self.COLOR_BORDER)
            empty_card.pack(fill="both", expand=True)

            tk.Label(empty_card, text="🛒 Your Cart is Empty", font=("Segoe UI", 16, "bold"), bg=self.COLOR_CARD_BG,
                     fg="#64748b").pack(pady=(0, 10))
            tk.Label(empty_card, text="Please select products from 'Products Selection' page first.",
                     font=("Segoe UI", 10), bg=self.COLOR_CARD_BG, fg="#94a3b8").pack(pady=(0, 20))

            btn_browse = tk.Button(empty_card, text="Go to Products Selection", font=("Segoe UI", 10, "bold"),
                                   bg=self.COLOR_PRIMARY, fg="white",
                                   bd=0, padx=20, pady=8, cursor="hand2", relief="flat",
                                   command=self.show_products_select_view)
            btn_browse.pack()
            return

        main_container = tk.Frame(self.content_area, bg=self.COLOR_MAIN)
        main_container.pack(fill="both", expand=True)

        # Left Table Panel
        left_table_panel = tk.Frame(main_container, bg=self.COLOR_CARD_BG, padx=15, pady=15, bd=1, relief="solid",
                                    highlightbackground=self.COLOR_BORDER)
        left_table_panel.pack(side="left", fill="both", expand=True, padx=(0, 15))

        tk.Label(left_table_panel, text="Selected Items in Cart", font=("Segoe UI", 11, "bold"), bg=self.COLOR_CARD_BG,
                 fg=self.COLOR_TEXT_DARK).pack(anchor="w", pady=(0, 10))

        cart_tree_frame = tk.Frame(left_table_panel, bg="white", bd=1, relief="solid",
                                   highlightbackground=self.COLOR_BORDER)
        cart_tree_frame.pack(fill="both", expand=True)

        self.checkout_tree = ttk.Treeview(cart_tree_frame, columns=("ID", "Name", "Qty", "Unit Price", "Total"),
                                          show="headings", style="Custom.Treeview")

        self.checkout_tree.heading("ID", text="Product ID")
        self.checkout_tree.heading("Name", text="Item Name")
        self.checkout_tree.heading("Qty", text="Quantity")
        self.checkout_tree.heading("Unit Price", text="Unit Price")
        self.checkout_tree.heading("Total", text="Total Price")

        self.checkout_tree.column("ID", width=90, anchor="center")
        self.checkout_tree.column("Name", width=180, anchor="w")
        self.checkout_tree.column("Qty", width=80, anchor="center")
        self.checkout_tree.column("Unit Price", width=110, anchor="e")
        self.checkout_tree.column("Total", width=120, anchor="e")

        self.checkout_tree.pack(fill="both", expand=True)

        btn_clear = tk.Button(left_table_panel, text="🗑️ Clear Cart", bg=self.COLOR_DANGER, fg="white",
                              font=("Segoe UI", 9, "bold"),
                              relief="flat", cursor="hand2", padx=12, pady=5, command=self.clear_cart)
        btn_clear.pack(anchor="w", pady=(10, 0))

        # Right Summary Panel
        right_summary_panel = tk.Frame(main_container, bg=self.COLOR_CARD_BG, padx=20, pady=20, bd=1, relief="solid",
                                       highlightbackground=self.COLOR_BORDER, width=320)
        right_summary_panel.pack(side="right", fill="y")

        tk.Label(right_summary_panel, text="Billing Summary", font=("Segoe UI", 12, "bold"), bg=self.COLOR_CARD_BG,
                 fg=self.COLOR_TEXT_DARK).pack(anchor="w", pady=(0, 15))

        tk.Label(right_summary_panel, text="Customer Phone:", font=("Segoe UI", 9, "bold"), bg=self.COLOR_CARD_BG,
                 fg="#475569").pack(anchor="w", pady=(0, 4))
        c_box, self.cust_phone_entry = self.create_styled_entry(right_summary_panel)
        c_box.pack(fill="x", pady=(0, 12))

        tk.Label(right_summary_panel, text="Discount (BDT):", font=("Segoe UI", 9, "bold"), bg=self.COLOR_CARD_BG,
                 fg="#475569").pack(anchor="w", pady=(0, 4))
        d_box, self.discount_entry = self.create_styled_entry(right_summary_panel)
        d_box.pack(fill="x", pady=(0, 15))
        self.discount_entry.insert(0, "0")
        self.discount_entry.bind("<KeyRelease>", lambda e: self.calculate_checkout_total())

        self.lbl_subtotal = tk.Label(right_summary_panel, text="Subtotal: 0.00 BDT", font=("Segoe UI", 10),
                                     bg=self.COLOR_CARD_BG, fg="#475569")
        self.lbl_subtotal.pack(anchor="w", pady=2)

        self.lbl_vat = tk.Label(right_summary_panel, text="VAT (5%): 0.00 BDT", font=("Segoe UI", 10),
                                bg=self.COLOR_CARD_BG, fg="#475569")
        self.lbl_vat.pack(anchor="w", pady=2)

        tk.Frame(right_summary_panel, bg=self.COLOR_BORDER, height=1).pack(fill="x", pady=10)

        self.lbl_grand_total = tk.Label(right_summary_panel, text="Total: 0.00 BDT", font=("Segoe UI", 15, "bold"),
                                        fg=self.COLOR_SUCCESS, bg=self.COLOR_CARD_BG)
        self.lbl_grand_total.pack(pady=10)

        btn_checkout = tk.Button(right_summary_panel, text=" Complete Sale & Print", bg=self.COLOR_SUCCESS, fg="white",
                                 font=("Segoe UI", 10, "bold"), pady=10, command=self.process_checkout, cursor="hand2",
                                 relief="flat")
        btn_checkout.pack(fill="x", side="bottom")

        self.refresh_checkout_table()

    def refresh_checkout_table(self):
        for row in self.checkout_tree.get_children():
            self.checkout_tree.delete(row)

        for idx, c in enumerate(self.cart):
            row_tag = "even" if idx % 2 == 0 else "odd"
            self.checkout_tree.insert("", "end", values=(c["id"], c["name"], c["qty"], f"{c['sell_price']:.2f}",
                                                         f"{c['total']:.2f}"), tags=(row_tag,))

        self.calculate_checkout_total()

    def calculate_checkout_total(self):
        subtotal = sum(c["total"] for c in self.cart)
        vat = subtotal * 0.05
        try:
            discount = float(self.discount_entry.get() or 0)
        except ValueError:
            discount = 0

        grand_total = max(0, subtotal + vat - discount)
        self.lbl_subtotal.config(text=f"Subtotal: {subtotal:.2f} BDT")
        self.lbl_vat.config(text=f"VAT (5%): {vat:.2f} BDT")
        self.lbl_grand_total.config(text=f"Total: {grand_total:.2f} BDT")

    def clear_cart(self):
        if messagebox.askyesno("Clear Cart", "Are you sure you want to remove all items from cart?"):
            self.cart = []
            self.show_checkout_cart_view()

    # ==================== CHECKOUT PROCESS & RECEIPT ====================
    def process_checkout(self):
        if not self.cart:
            messagebox.showwarning("Empty Cart", "No items in cart!")
            return

        phone = self.cust_phone_entry.get().strip()
        cust_name = "Guest"

        if phone:
            if phone in self.customers:
                cust_name = self.customers[phone]["name"]
            else:
                cust_name = "Registered Customer"
                self.customers[phone] = {"name": cust_name, "address": "N/A", "history": []}

        subtotal = sum(c["total"] for c in self.cart)
        vat = subtotal * 0.05
        try:
            discount = float(self.discount_entry.get() or 0)
        except ValueError:
            discount = 0

        grand_total = max(0, subtotal + vat - discount)

        # 1. Update Stock
        for c in self.cart:
            self.products[c["id"]]["stock"] -= c["qty"]

        # 2. Deep Copy Cart items before clearing for cash memo receipt
        current_cart_items = copy.deepcopy(self.cart)

        sale_record = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cashier": self.current_user["name"],
            "customer": cust_name,
            "items": current_cart_items,
            "subtotal": subtotal,
            "vat": vat,
            "discount": discount,
            "grand_total": grand_total,
            "payment_mode": "CASH"
        }

        # 3. Append to Sales Database
        self.sales.append(sale_record)
        if phone in self.customers:
            self.customers[phone]["history"].append(sale_record)

        self.save_data(SALES_FILE, self.sales)
        self.save_data(PRODUCTS_FILE, self.products)
        self.save_data(CUSTOMERS_FILE, self.customers)

        # 4. Open Receipt Popup first, then clear cart
        self.show_receipt_modal(sale_record)
        self.cart = []
        self.show_products_select_view()

    def show_receipt_modal(self, sale):
        modal = tk.Toplevel(self.root)
        modal.title("Cash Memo / Receipt")
        modal.geometry("380x550")
        modal.configure(bg="#ffffff")

        txt = tk.Text(modal, font=("Courier", 9), bg="#ffffff", bd=0, padx=10, pady=10)
        txt.pack(fill="both", expand=True)

        receipt_text = f"{'SUPER SHOP MANAGEMENT':^36}\n"
        receipt_text += f"{'Dhaka, Bangladesh':^36}\n"
        receipt_text += f"{'-'*36}\n"
        receipt_text += f"Date: {sale['date']}\n"
        receipt_text += f"Cashier: {sale['cashier']}\n"
        receipt_text += f"Customer: {sale['customer']}\n"
        receipt_text += f"{'-'*36}\n"
        receipt_text += f"{'Item':<16}{'Qty':<5}{'Price':<7}{'Total':<8}\n"
        receipt_text += f"{'-'*36}\n"

        for item in sale["items"]:
            name = item["name"][:15]
            receipt_text += f"{name:<16}{item['qty']:<5}{item['sell_price']:<7.2f}{item['total']:<8.2f}\n"

        receipt_text += f"{'-'*36}\n"
        receipt_text += f"{'Subtotal:':<24}{sale['subtotal']:>10.2f}\n"
        receipt_text += f"{'VAT (5%):':<24}{sale['vat']:>10.2f}\n"
        receipt_text += f"{'Discount:':<24}{sale['discount']:>10.2f}\n"
        receipt_text += f"{'Grand Total:':<24}{sale['grand_total']:>10.2f}\n"
        receipt_text += f"{'='*36}\n"
        receipt_text += f"{'Thank you for shopping with us!':^36}\n"

        txt.insert("1.0", receipt_text)
        txt.config(state="disabled")

        tk.Button(modal, text="Print / Close", bg=self.COLOR_PRIMARY, fg="white", font=("Segoe UI", 10, "bold"),
                  command=modal.destroy, relief="flat", pady=6).pack(fill="x")

    # ==================== REPORTS VIEW ====================
    def show_reports_view(self, filter_type="ALL"):
        self.clear_content_area()

        tk.Label(self.content_area, text="📊 Sales & Profit Reports Dashboard", font=("Segoe UI", 16, "bold"),
                 bg=self.COLOR_MAIN, fg=self.COLOR_TEXT_DARK).pack(anchor="w", pady=(0, 15))

        now = datetime.now()
        today_str = now.strftime("%Y-%m-%d")
        week_ago = now - timedelta(days=7)
        first_day_of_month = now.replace(day=1)

        stats = {
            "daily": {"sales": 0, "profit": 0, "orders": 0},
            "weekly": {"sales": 0, "profit": 0, "orders": 0},
            "monthly": {"sales": 0, "profit": 0, "orders": 0},
            "total": {"sales": 0, "profit": 0, "orders": len(self.sales)}
        }

        filtered_sales = []

        for sale in self.sales:
            sale_date = datetime.strptime(sale["date"], "%Y-%m-%d %H:%M:%S")
            sale_rev = sale["grand_total"]
            sale_cost = sum(item["buy_price"] * item["qty"] for item in sale["items"])
            sale_profit = sale_rev - sale_cost

            stats["total"]["sales"] += sale_rev
            stats["total"]["profit"] += sale_profit

            if sale_date.strftime("%Y-%m-%d") == today_str:
                stats["daily"]["sales"] += sale_rev
                stats["daily"]["profit"] += sale_profit
                stats["daily"]["orders"] += 1
                if filter_type == "DAILY":
                    filtered_sales.append(sale)

            if sale_date >= week_ago:
                stats["weekly"]["sales"] += sale_rev
                stats["weekly"]["profit"] += sale_profit
                stats["weekly"]["orders"] += 1
                if filter_type == "WEEKLY":
                    filtered_sales.append(sale)

            if sale_date >= first_day_of_month:
                stats["monthly"]["sales"] += sale_rev
                stats["monthly"]["profit"] += sale_profit
                stats["monthly"]["orders"] += 1
                if filter_type == "MONTHLY":
                    filtered_sales.append(sale)

            if filter_type == "ALL":
                filtered_sales.append(sale)

        cards_frame = tk.Frame(self.content_area, bg=self.COLOR_MAIN)
        cards_frame.pack(fill="x", pady=(0, 15))

        def create_report_card(parent, title, sales_val, profit_val, orders_val, color):
            card = tk.Frame(parent, bg=color, padx=15, pady=12)
            card.pack(side="left", fill="both", expand=True, padx=4)

            tk.Label(card, text=title, font=("Segoe UI", 10, "bold"), fg="white", bg=color).pack(anchor="w")
            tk.Label(card, text=f"{sales_val:.2f} BDT", font=("Segoe UI", 14, "bold"), fg="white",
                     bg=color).pack(anchor="w", pady=(4, 0))
            tk.Label(card, text=f"Profit: {profit_val:.2f} BDT", font=("Segoe UI", 9), fg="#f8fafc", bg=color).pack(
                anchor="w")
            tk.Label(card, text=f"Orders: {orders_val}", font=("Segoe UI", 8, "italic"), fg="#e2e8f0", bg=color).pack(
                anchor="w")

        create_report_card(cards_frame, "Daily (Today)", stats["daily"]["sales"], stats["daily"]["profit"],
                           stats["daily"]["orders"], self.COLOR_SUCCESS)
        create_report_card(cards_frame, "Weekly (7 Days)", stats["weekly"]["sales"], stats["weekly"]["profit"],
                           stats["weekly"]["orders"], self.COLOR_WARNING)
        create_report_card(cards_frame, "Monthly (Month)", stats["monthly"]["sales"], stats["monthly"]["profit"],
                           stats["monthly"]["orders"], self.COLOR_PURPLE)
        create_report_card(cards_frame, "Lifetime Total", stats["total"]["sales"], stats["total"]["profit"],
                           stats["total"]["orders"], self.COLOR_PRIMARY)

        filter_bar = tk.Frame(self.content_area, bg=self.COLOR_CARD_BG, padx=12, pady=10, bd=1, relief="solid",
                              highlightbackground=self.COLOR_BORDER)
        filter_bar.pack(fill="x", pady=(0, 15))

        tk.Label(filter_bar, text="Filter Log:", font=("Segoe UI", 10, "bold"), bg=self.COLOR_CARD_BG,
                 fg=self.COLOR_TEXT_DARK).pack(side="left", padx=(0, 10))

        def create_filter_btn(text, bg_color, cmd):
            btn = tk.Button(filter_bar, text=text, bg=bg_color, fg="white", font=("Segoe UI", 9, "bold"),
                            command=cmd, relief="flat", cursor="hand2", padx=10, pady=4)
            btn.pack(side="left", padx=4)

        create_filter_btn("All Transactions", self.COLOR_BG, lambda: self.show_reports_view("ALL"))
        create_filter_btn("Daily", self.COLOR_SUCCESS, lambda: self.show_reports_view("DAILY"))
        create_filter_btn("Weekly", self.COLOR_WARNING, lambda: self.show_reports_view("WEEKLY"))
        create_filter_btn("Monthly", self.COLOR_PURPLE, lambda: self.show_reports_view("MONTHLY"))

        tree_frame = tk.Frame(self.content_area, bg="white", bd=1, relief="solid",
                              highlightbackground=self.COLOR_BORDER)
        tree_frame.pack(fill="both", expand=True)

        tree = ttk.Treeview(tree_frame, columns=("Date", "Customer", "Cashier", "Grand Total", "Profit"),
                            show="headings", style="Custom.Treeview")
        for col in ("Date", "Customer", "Cashier", "Grand Total", "Profit"):
            tree.heading(col, text=col)
            tree.column(col, width=130, anchor="center" if col in ["Date", "Grand Total", "Profit"] else "w")
        tree.pack(fill="both", expand=True)

        tree.tag_configure("odd", background="#f8fafc")
        tree.tag_configure("even", background="#ffffff")

        for idx, s in enumerate(reversed(filtered_sales)):
            s_cost = sum(item["buy_price"] * item["qty"] for item in s["items"])
            s_profit = s["grand_total"] - s_cost
            row_tag = "even" if idx % 2 == 0 else "odd"
            tree.insert("", "end", values=(s["date"], s["customer"], s["cashier"], f"{s['grand_total']:.2f} BDT",
                                           f"{s_profit:.2f} BDT"), tags=(row_tag,))

    # ==================== INVENTORY VIEW ====================
    def show_inventory_view(self):
        self.clear_content_area()

        tk.Label(
            self.content_area,
            text="📦 Inventory & Product Management",
            font=("Segoe UI", 16, "bold"),
            bg=self.COLOR_MAIN,
            fg=self.COLOR_TEXT_DARK
        ).pack(anchor="w", pady=(0, 15))

        form_card = tk.Frame(
            self.content_area,
            bg=self.COLOR_CARD_BG,
            padx=20,
            pady=15,
            bd=1,
            relief="solid",
            highlightbackground=self.COLOR_BORDER
        )
        form_card.pack(fill="x", pady=(0, 15))

        tk.Label(
            form_card,
            text="Add / Edit Product Details",
            font=("Segoe UI", 11, "bold"),
            bg=self.COLOR_CARD_BG,
            fg="#334155"
        ).grid(row=0, column=0, columnspan=6, sticky="w", pady=(0, 12))

        def create_field(parent, label_text, row, col):
            tk.Label(
                parent, text=label_text, font=("Segoe UI", 9, "bold"),
                bg=self.COLOR_CARD_BG, fg="#475569"
            ).grid(row=row, column=col, sticky="w", padx=(10, 5), pady=6)

            box_frame, entry = self.create_styled_entry(parent)
            box_frame.grid(row=row, column=col + 1, sticky="ew", padx=(0, 15), pady=6)
            return entry

        for i in range(6):
            form_card.grid_columnconfigure(i, weight=1)

        e_id = create_field(form_card, "Product ID:", 1, 0)
        e_name = create_field(form_card, "Name:", 1, 2)
        e_cat = create_field(form_card, "Category:", 1, 4)

        e_buy = create_field(form_card, "Purchase Price:", 2, 0)
        e_sell = create_field(form_card, "Selling Price:", 2, 2)
        e_stock = create_field(form_card, "Stock Qty:", 2, 4)

        btn_frame = tk.Frame(self.content_area, bg=self.COLOR_MAIN)
        btn_frame.pack(fill="x", pady=(0, 15))

        def add_product():
            pid = e_id.get().strip()
            name = e_name.get().strip()
            cat = e_cat.get().strip() or "General"

            if not pid or not name:
                messagebox.showerror("Error", "Product ID and Name are required!")
                return

            if pid in self.products:
                messagebox.showerror("Error", f"Product ID '{pid}' already exists! Use 'Update Product' to modify.")
                return

            try:
                buy_p = float(e_buy.get() or 0)
                sell_p = float(e_sell.get() or 0)
                stock = int(e_stock.get() or 0)
            except ValueError:
                messagebox.showerror("Error", "Price and Stock must be valid numbers!")
                return

            self.products[pid] = {
                "name": name, "category": cat, "buy_price": buy_p,
                "sell_price": sell_p, "stock": stock
            }
            self.save_data(PRODUCTS_FILE, self.products)
            messagebox.showinfo("Success", f"Product '{name}' added successfully!")
            self.show_inventory_view()

        def update_product():
            pid = e_id.get().strip()
            if not pid or pid not in self.products:
                messagebox.showerror("Error", "Valid Product ID is required to update!")
                return

            try:
                self.products[pid]["name"] = e_name.get().strip() or self.products[pid]["name"]
                self.products[pid]["category"] = e_cat.get().strip() or self.products[pid]["category"]
                self.products[pid]["buy_price"] = float(e_buy.get() or self.products[pid]["buy_price"])
                self.products[pid]["sell_price"] = float(e_sell.get() or self.products[pid]["sell_price"])
                self.products[pid]["stock"] = int(e_stock.get() or self.products[pid]["stock"])
            except ValueError:
                messagebox.showerror("Error", "Invalid Number inputs!")
                return

            self.save_data(PRODUCTS_FILE, self.products)
            messagebox.showinfo("Success", f"Product '{pid}' updated successfully!")
            self.show_inventory_view()

        def delete_product():
            selected = inv_tree.selection()
            if not selected:
                messagebox.showwarning("Warning", "Select a product from table to delete.")
                return
            pid = inv_tree.item(selected[0])["values"][0]
            if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Product ID: {pid}?"):
                del self.products[str(pid)]
                self.save_data(PRODUCTS_FILE, self.products)
                messagebox.showinfo("Deleted", "Product deleted successfully!")
                self.show_inventory_view()

        tk.Button(btn_frame, text="➕ Add Product", bg=self.COLOR_SUCCESS, fg="white", font=("Segoe UI", 9, "bold"),
                  relief="flat", cursor="hand2", padx=15, pady=6, command=add_product).pack(side="left", padx=(0, 10))

        tk.Button(btn_frame, text="✏️ Update Product", bg=self.COLOR_PRIMARY, fg="white", font=("Segoe UI", 9, "bold"),
                  relief="flat", cursor="hand2", padx=15, pady=6, command=update_product).pack(side="left", padx=(0, 10))

        tk.Button(btn_frame, text="🗑️ Delete Selected", bg=self.COLOR_DANGER, fg="white", font=("Segoe UI", 9, "bold"),
                  relief="flat", cursor="hand2", padx=15, pady=6, command=delete_product).pack(side="left")

        tree_frame = tk.Frame(self.content_area, bg="white", bd=1, relief="solid", highlightbackground=self.COLOR_BORDER)
        tree_frame.pack(fill="both", expand=True)

        inv_tree = ttk.Treeview(tree_frame, columns=("ID", "Name", "Category", "Buy Price", "Sell Price", "Stock"),
                                show="headings", style="Custom.Treeview")

        for col in ("ID", "Name", "Category", "Buy Price", "Sell Price", "Stock"):
            inv_tree.heading(col, text=col)
            inv_tree.column(col, anchor="center" if col in ["ID", "Stock"] else "w", width=120)

        inv_tree.pack(fill="both", expand=True)

        inv_tree.tag_configure("odd", background="#f8fafc")
        inv_tree.tag_configure("even", background="#ffffff")

        def on_tree_select(event):
            selected = inv_tree.selection()
            if selected:
                item = inv_tree.item(selected[0])["values"]
                e_id.delete(0, tk.END); e_id.insert(0, str(item[0]))
                e_name.delete(0, tk.END); e_name.insert(0, str(item[1]))
                e_cat.delete(0, tk.END); e_cat.insert(0, str(item[2]))
                e_buy.delete(0, tk.END); e_buy.insert(0, str(item[3]).replace(" BDT", ""))
                e_sell.delete(0, tk.END); e_sell.insert(0, str(item[4]).replace(" BDT", ""))
                e_stock.delete(0, tk.END); e_stock.insert(0, str(item[5]))

        inv_tree.bind("<<TreeviewSelect>>", on_tree_select)

        for idx, (pid, pinfo) in enumerate(self.products.items()):
            row_tag = "even" if idx % 2 == 0 else "odd"
            inv_tree.insert("", "end", values=(pid, pinfo["name"], pinfo.get("category", "General"),
                                               f"{pinfo['buy_price']:.2f} BDT", f"{pinfo['sell_price']:.2f} BDT",
                                               pinfo["stock"]), tags=(row_tag,))

    # ==================== CUSTOMERS VIEW ====================
    def show_customers_view(self):
        self.clear_content_area()

        tk.Label(self.content_area, text="🤝 Customer Management", font=("Segoe UI", 16, "bold"),
                 bg=self.COLOR_MAIN, fg=self.COLOR_TEXT_DARK).pack(anchor="w", pady=(0, 15))

        tree_frame = tk.Frame(self.content_area, bg="white", bd=1, relief="solid", highlightbackground=self.COLOR_BORDER)
        tree_frame.pack(fill="both", expand=True)

        cust_tree = ttk.Treeview(tree_frame, columns=("Phone", "Name", "Total Orders"), show="headings", style="Custom.Treeview")
        for col in ("Phone", "Name", "Total Orders"):
            cust_tree.heading(col, text=col)
            cust_tree.column(col, width=150, anchor="center" if col != "Name" else "w")
        cust_tree.pack(fill="both", expand=True)

        for idx, (phone, cinfo) in enumerate(self.customers.items()):
            row_tag = "even" if idx % 2 == 0 else "odd"
            cust_tree.insert("", "end", values=(phone, cinfo["name"], len(cinfo.get("history", []))), tags=(row_tag,))

    # ==================== USER MANAGEMENT VIEW ====================
    def show_users_view(self):
        self.clear_content_area()

        tk.Label(self.content_area, text="👥 User Management (Admin Only)", font=("Segoe UI", 16, "bold"),
                 bg=self.COLOR_MAIN, fg=self.COLOR_TEXT_DARK).pack(anchor="w", pady=(0, 15))

        tree_frame = tk.Frame(self.content_area, bg="white", bd=1, relief="solid", highlightbackground=self.COLOR_BORDER)
        tree_frame.pack(fill="both", expand=True)

        user_tree = ttk.Treeview(tree_frame, columns=("Username", "Name", "Role"), show="headings", style="Custom.Treeview")
        for col in ("Username", "Name", "Role"):
            user_tree.heading(col, text=col)
            user_tree.column(col, width=150, anchor="center" if col == "Role" else "w")
        user_tree.pack(fill="both", expand=True)

        for idx, (uname, uinfo) in enumerate(self.users.items()):
            row_tag = "even" if idx % 2 == 0 else "odd"
            user_tree.insert("", "end", values=(uname, uinfo["name"], uinfo["role"]), tags=(row_tag,))


if __name__ == "__main__":
    root = tk.Tk()
    app = SuperShopGUI(root)
    root.mainloop()