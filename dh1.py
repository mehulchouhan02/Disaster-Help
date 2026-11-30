
import tkinter as tk
from tkinter import messagebox
import webbrowser
from urllib.parse import quote_plus

# ==========================================
# DISASTER HELP - EMERGENCY ASSISTANCE APP
# ==========================================

root = tk.Tk()
root.title("Disaster Help")
root.geometry("390x720")
root.minsize(300, 400)
root.configure(bg="#101D38")

# ==========================================
# COLOUR THEME
# ==========================================

BG = "#101D38"
CARD = "#1C2D4D"
CARD2 = "#24385C"
BLUE = "#82B5FF"
MINT = "#50D9AA"
WHITE = "#FFFFFF"
MUTED = "#B4C3DC"
RED = "#FF7777"
PURPLE = "#B7A3FF"

location = tk.StringVar()

# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BG, height=58)
header.pack(side="top", fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="DH",
    bg="#29477D",
    fg=WHITE,
    font=("Arial", 13, "bold"),
    padx=11,
    pady=6
).pack(side="left", padx=(9, 7), pady=8)

tk.Label(
    header,
    text="DISASTER HELP",
    bg=BG,
    fg=WHITE,
    font=("Arial", 13, "bold"),
    anchor="w"
).pack(side="left", fill="x", expand=True)

tk.Label(
    header,
    text="SAFETY APP",
    bg="#123F3D",
    fg=MINT,
    font=("Arial", 8, "bold"),
    padx=7,
    pady=5
).pack(side="right", padx=8)

# ==========================================
# SCROLLABLE CONTENT
# ==========================================

navigation = tk.Frame(root, bg=WHITE, height=47)
navigation.pack(side="bottom", fill="x")
navigation.pack_propagate(False)

middle = tk.Frame(root, bg=BG)
middle.pack(fill="both", expand=True)

canvas = tk.Canvas(
    middle,
    bg=BG,
    highlightthickness=0,
    borderwidth=0
)

scrollbar = tk.Scrollbar(
    middle,
    orient="vertical",
    command=canvas.yview,
    width=10
)

canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

page = tk.Frame(canvas, bg=BG)

page_window = canvas.create_window(
    (0, 0),
    window=page,
    anchor="nw"
)


def update_scroll(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))


def resize_page(event):
    canvas.itemconfigure(page_window, width=event.width)
    update_scroll()


page.bind("<Configure>", update_scroll)
canvas.bind("<Configure>", resize_page)

# ==========================================
# TOUCH SCROLLING
# ==========================================

scroll_state = {"last_y": None}


def touch_start(event):
    scroll_state["last_y"] = event.y_root


def touch_move(event):
    if scroll_state["last_y"] is not None:
        difference = scroll_state["last_y"] - event.y_root

        if abs(difference) > 2:
            canvas.yview_scroll(
                int(difference / 12),
                "units"
            )

        scroll_state["last_y"] = event.y_root


def touch_end(event):
    scroll_state["last_y"] = None


root.bind_all("<ButtonPress-1>", touch_start)
root.bind_all("<B1-Motion>", touch_move)
root.bind_all("<ButtonRelease-1>", touch_end)


def mouse_scroll(event):
    if hasattr(event, "delta") and event.delta:
        canvas.yview_scroll(
            -1 if event.delta > 0 else 1,
            "units"
        )


canvas.bind_all("<MouseWheel>", mouse_scroll)

# ==========================================
# DESIGN FUNCTIONS
# ==========================================

def clear_page():
    for widget in page.winfo_children():
        widget.destroy()

    canvas.yview_moveto(0)


def make_card(parent, color=CARD):
    return tk.Frame(
        parent,
        bg=color,
        padx=11,
        pady=10
    )


def heading(title, subtitle):
    tk.Label(
        page,
        text=title,
        bg=BG,
        fg=WHITE,
        font=("Arial", 17, "bold"),
        wraplength=350,
        justify="left"
    ).pack(anchor="w", padx=12, pady=(12, 3))

    tk.Label(
        page,
        text=subtitle,
        bg=BG,
        fg=MUTED,
        font=("Arial", 9),
        wraplength=350,
        justify="left"
    ).pack(anchor="w", padx=12, pady=(0, 10))


def make_button(parent, text, command, color=MINT):
    tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=BG,
        activebackground=color,
        activeforeground=BG,
        font=("Arial", 9, "bold"),
        relief="flat",
        bd=0,
        pady=10
    ).pack(fill="x", padx=5, pady=4)


def add_navigation(active):
    for widget in navigation.winfo_children():
        widget.destroy()

    pages = [
        ("HOME", show_home, "home"),
        ("NEARBY HELP", show_nearby, "nearby"),
        ("SAFETY GUIDE", show_guide, "guide")
    ]

    for name, command, identifier in pages:
        selected = identifier == active

        tk.Button(
            navigation,
            text=name,
            command=command,
            bg=WHITE,
            fg="#2869C7" if selected else "#78869A",
            activebackground=WHITE,
            activeforeground="#2869C7",
            font=("Arial", 8, "bold"),
            relief="flat",
            bd=0
        ).pack(side="left", expand=True, fill="both")


# ==========================================
# LOCATION AND MAP SEARCH
# ==========================================

def search_nearby(service):
    area = location.get().strip()

    if not area:
        messagebox.showwarning(
            "Location Required",
            "Please enter your city or area first."
        )
        return

    query = service + " near " + area

    url = (
        "https://www.google.com/maps/search/?api=1&query="
        + quote_plus(query)
    )

    try:
        webbrowser.open(url)
    except Exception:
        messagebox.showerror(
            "Unable to Open Maps",
            "Please check your internet connection."
        )


# ==========================================
# EMERGENCY CALL
# ==========================================

def emergency_call(number="112"):
    answer = messagebox.askyesno(
        "Emergency Call",
        "Do you want to call emergency number "
        + number + "?\n\nOnly continue if you need real assistance."
    )

    if answer:
        try:
            webbrowser.open("tel:" + number)
        except Exception:
            messagebox.showinfo(
                "Emergency Number",
                "Please dial " + number + " manually."
            )


# ==========================================
# PAGE 1 - HOME
# ==========================================

def show_home():
    clear_page()
    add_navigation("home")

    heading(
        "Your Safety Companion",
        "Be prepared. Stay protected. Get help when you need it."
    )

    # HERO CARD
    hero = make_card(page)
    hero.pack(fill="x", padx=9, pady=4)

    tk.Label(
        hero,
        text="DISASTER MANAGEMENT ASSISTANT",
        bg=CARD,
        fg=BLUE,
        font=("Arial", 8, "bold")
    ).pack(anchor="w")

    tk.Label(
        hero,
        text="Help is closer than you think.",
        bg=CARD,
        fg=WHITE,
        font=("Arial", 15, "bold"),
        wraplength=300,
        justify="left"
    ).pack(anchor="w", pady=7)

    tk.Label(
        hero,
        text="Find nearby shelters, hospitals, rescue "
             "services and essential supplies.",
        bg=CARD,
        fg=MUTED,
        font=("Arial", 9),
        wraplength=300,
        justify="left"
    ).pack(anchor="w")

    # EMERGENCY SOS CARD
    sos = make_card(page, "#422B3D")
    sos.pack(fill="x", padx=9, pady=6)

    tk.Label(
        sos,
        text="EMERGENCY ASSISTANCE",
        bg="#422B3D",
        fg=RED,
        font=("Arial", 9, "bold")
    ).pack(anchor="w")

    tk.Label(
        sos,
        text="Need immediate help?",
        bg="#422B3D",
        fg=WHITE,
        font=("Arial", 13, "bold")
    ).pack(anchor="w", pady=5)

    tk.Label(
        sos,
        text="Call India's integrated emergency number.",
        bg="#422B3D",
        fg=MUTED,
        font=("Arial", 9)
    ).pack(anchor="w")

    make_button(
        sos,
        "CALL EMERGENCY 112",
        lambda: emergency_call("112"),
        RED
    )

    # QUICK SERVICES
    tk.Label(
        page,
        text="QUICK ACCESS",
        bg=BG,
        fg=WHITE,
        font=("Arial", 12, "bold")
    ).pack(anchor="w", padx=12, pady=(10, 5))

    quick_services = [
        ("HOSPITALS", "hospital"),
        ("POLICE STATIONS", "police station"),
        ("FIRE DEPARTMENTS", "fire station"),
        ("EMERGENCY SHELTERS", "emergency shelter")
    ]

    for label, service in quick_services:
        card = make_card(page, CARD2)
        card.pack(fill="x", padx=9, pady=3)

        tk.Button(
            card,
            text=label + "   >",
            command=lambda s=service: (
                show_nearby(),
                search_nearby(s)
            ),
            bg=CARD2,
            fg=WHITE,
            activebackground=CARD2,
            activeforeground=MINT,
            font=("Arial", 10, "bold"),
            relief="flat",
            anchor="w"
        ).pack(fill="x")

    # LOCATION INPUT
    location_card = make_card(page)
    location_card.pack(fill="x", padx=9, pady=6)

    tk.Label(
        location_card,
        text="YOUR CURRENT AREA",
        bg=CARD,
        fg=BLUE,
        font=("Arial", 9, "bold")
    ).pack(anchor="w")

    location_entry = tk.Entry(
        location_card,
        textvariable=location,
        bg="#293D60",
        fg=WHITE,
        insertbackground=WHITE,
        font=("Arial", 11),
        relief="flat",
        bd=0
    )

    location_entry.pack(fill="x", ipady=8, pady=7)

    tk.Label(
        location_card,
        text="Enter your city, locality or area.",
        bg=CARD,
        fg=MUTED,
        font=("Arial", 8)
    ).pack(anchor="w")

    make_button(
        location_card,
        "FIND NEARBY HELP  >",
        show_nearby
    )

    tk.Label(
        page,
        text="YOUR SAFETY MATTERS.",
        bg=BG,
        fg=MINT,
        font=("Arial", 9, "bold")
    ).pack(pady=12)

    tk.Frame(page, bg=BG, height=12).pack()


# ==========================================
# PAGE 2 - NEARBY HELP
# ==========================================

def show_nearby():
    clear_page()
    add_navigation("nearby")

    heading(
        "Find Nearby Help",
        "Search for important services around your location."
    )

    # LOCATION CARD
    loc_card = make_card(page)
    loc_card.pack(fill="x", padx=9, pady=4)

    tk.Label(
        loc_card,
        text="ENTER YOUR LOCATION",
        bg=CARD,
        fg=BLUE,
        font=("Arial", 9, "bold")
    ).pack(anchor="w")

    tk.Entry(
        loc_card,
        textvariable=location,
        bg="#293D60",
        fg=WHITE,
        insertbackground=WHITE,
        font=("Arial", 11),
        relief="flat",
        bd=0
    ).pack(fill="x", ipady=8, pady=7)

    tk.Label(
        loc_card,
        text="Example: Bhopal, MP or Arera Colony",
        bg=CARD,
        fg=MUTED,
        font=("Arial", 8)
    ).pack(anchor="w")

    # EMERGENCY SERVICES
    tk.Label(
        page,
        text="EMERGENCY SERVICES",
        bg=BG,
        fg=RED,
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=12, pady=(12, 4))

    emergency_services = [
        ("POLICE STATION", "police station"),
        ("FIRE STATION", "fire station"),
        ("HOSPITALS", "hospitals"),
        ("MEDICAL STORES", "medical stores pharmacies"),
        ("EMERGENCY SHELTERS", "emergency shelters"),
        ("AMBULANCE SERVICES", "ambulance services")
    ]

    for label, service in emergency_services:
        card = make_card(page, CARD2)
        card.pack(fill="x", padx=9, pady=3)

        tk.Button(
            card,
            text="+  " + label,
            command=lambda s=service: search_nearby(s),
            bg=CARD2,
            fg=WHITE,
            activebackground=CARD2,
            activeforeground=MINT,
            font=("Arial", 9, "bold"),
            relief="flat",
            anchor="w"
        ).pack(fill="x")

    # ESSENTIAL SUPPLIES
    tk.Label(
        page,
        text="ESSENTIAL SUPPLIES",
        bg=BG,
        fg=MINT,
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=12, pady=(12, 4))

    supplies = [
        ("GROCERY STORES", "grocery stores"),
        ("DRINKING WATER", "drinking water suppliers"),
        ("FOOD CENTRES", "food distribution centres"),
        ("FUEL STATIONS", "petrol pumps")
    ]

    for label, service in supplies:
        card = make_card(page, CARD2)
        card.pack(fill="x", padx=9, pady=3)

        tk.Button(
            card,
            text="+  " + label,
            command=lambda s=service: search_nearby(s),
            bg=CARD2,
            fg=WHITE,
            activebackground=CARD2,
            activeforeground=MINT,
            font=("Arial", 9, "bold"),
            relief="flat",
            anchor="w"
        ).pack(fill="x")

    # PEOPLE AND PROFESSIONALS
    tk.Label(
        page,
        text="PEOPLE & PROFESSIONALS",
        bg=BG,
        fg=PURPLE,
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=12, pady=(12, 4))

    professionals = [
        ("DOCTORS", "doctors"),
        ("RESCUE VOLUNTEERS", "disaster rescue volunteers"),
        ("RELIEF ORGANISATIONS", "disaster relief organisations"),
        ("VETERINARY HELP", "veterinary hospitals")
    ]

    for label, service in professionals:
        card = make_card(page, CARD2)
        card.pack(fill="x", padx=9, pady=3)

        tk.Button(
            card,
            text="+  " + label,
            command=lambda s=service: search_nearby(s),
            bg=CARD2,
            fg=WHITE,
            activebackground=CARD2,
            activeforeground=MINT,
            font=("Arial", 9, "bold"),
            relief="flat",
            anchor="w"
        ).pack(fill="x")

    tk.Label(
        page,
        text="Results are provided by Google Maps. "
             "Always verify availability before travelling.",
        bg=BG,
        fg=MUTED,
        font=("Arial", 8),
        wraplength=310,
        justify="center"
    ).pack(pady=12)

    tk.Frame(page, bg=BG, height=12).pack()


# ==========================================
# PAGE 3 - SAFETY GUIDE
# ==========================================

def show_guide():
    clear_page()
    add_navigation("guide")

    heading(
        "Disaster Safety Guide",
        "Learn how to protect yourself during natural disasters."
    )

    # EMERGENCY NUMBERS
    contacts = make_card(page, "#422B3D")
    contacts.pack(fill="x", padx=9, pady=4)

    tk.Label(
        contacts,
        text="IMPORTANT EMERGENCY NUMBERS - INDIA",
        bg="#422B3D",
        fg=RED,
        font=("Arial", 9, "bold")
    ).pack(anchor="w", pady=4)

    numbers = [
        ("112", "Integrated Emergency Number"),
        ("101", "Fire Department"),
        ("102", "Ambulance Service"),
        ("100", "Police Helpline")
    ]

    for number, service in numbers:
        row = tk.Frame(contacts, bg="#422B3D")
        row.pack(fill="x", pady=3)

        tk.Label(
            row,
            text=number + " - " + service,
            bg="#422B3D",
            fg=WHITE,
            font=("Arial", 9)
        ).pack(side="left")

        tk.Button(
            row,
            text="CALL",
            command=lambda n=number: emergency_call(n),
            bg=RED,
            fg=WHITE,
            font=("Arial", 8, "bold"),
            relief="flat"
        ).pack(side="right")

    # DISASTER INSTRUCTIONS
    tk.Label(
        page,
        text="SELECT A NATURAL DISASTER",
        bg=BG,
        fg=BLUE,
        font=("Arial", 11, "bold")
    ).pack(anchor="w", padx=12, pady=(13, 6))

    guide_card = make_card(page)
    guide_card.pack(fill="x", padx=9, pady=4)

    guide_text = tk.Label(
        guide_card,
        text="Select a disaster below to read safety instructions.",
        bg=CARD,
        fg=MUTED,
        font=("Arial", 9),
        justify="left",
        wraplength=310,
        anchor="w"
    )

    guide_text.pack(fill="x", pady=8)

    instructions = {

        "EARTHQUAKE": (
            "EARTHQUAKE SAFETY\n\n"
            "1. DROP, COVER AND HOLD ON.\n\n"
            "2. Take shelter under a strong table "
            "or desk.\n\n"
            "3. Stay away from windows, glass and "
            "heavy objects.\n\n"
            "4. Do not use elevators.\n\n"
            "5. If outdoors, move away from buildings, "
            "electric poles and trees.\n\n"
            "6. After shaking stops, move carefully "
            "to an open area.\n\n"
            "7. Expect aftershocks and follow "
            "official instructions."
        ),

        "FLOOD": (
            "FLOOD SAFETY\n\n"
            "1. Move to higher ground immediately.\n\n"
            "2. Never walk or drive through "
            "floodwater.\n\n"
            "3. Stay away from electric poles "
            "and fallen wires.\n\n"
            "4. Keep drinking water and food "
            "in waterproof bags.\n\n"
            "5. Follow official evacuation orders.\n\n"
            "6. Avoid contaminated water."
        ),

        "TSUNAMI": (
            "TSUNAMI SAFETY\n\n"
            "1. If you feel a strong or long "
            "earthquake near the coast, move "
            "inland or to higher ground.\n\n"
            "2. Do not wait to see the waves.\n\n"
            "3. Stay away from beaches and "
            "coastal areas.\n\n"
            "4. Follow official evacuation routes.\n\n"
            "5. Never return until authorities "
            "declare the area safe."
        ),

        "CYCLONE": (
            "CYCLONE SAFETY\n\n"
            "1. Stay inside a strong building.\n\n"
            "2. Keep away from windows and doors.\n\n"
            "3. Store drinking water, food, "
            "medicines and a flashlight.\n\n"
            "4. Secure loose outdoor objects "
            "before the storm arrives.\n\n"
            "5. Do not go outside during the "
            "eye of the cyclone.\n\n"
            "6. Follow official weather warnings."
        ),

        "LANDSLIDE": (
            "LANDSLIDE SAFETY\n\n"
            "1. Move away from slopes and "
            "unstable hillsides.\n\n"
            "2. Watch for cracks in the ground "
            "and unusual water flow.\n\n"
            "3. Do not cross active landslide areas.\n\n"
            "4. Move to safer, stable ground.\n\n"
            "5. Listen to local authorities "
            "and evacuation instructions."
        ),

        "STORM": (
            "STORM SAFETY\n\n"
            "1. Stay indoors and close windows.\n\n"
            "2. Avoid trees, electric poles "
            "and open fields.\n\n"
            "3. Unplug sensitive electrical devices "
            "if safe to do so.\n\n"
            "4. Do not touch fallen power lines.\n\n"
            "5. Keep a torch and emergency kit ready.\n\n"
            "6. Follow official weather alerts."
        )
    }

    def show_instructions(disaster):
        guide_text.config(
            text=instructions[disaster],
            fg=WHITE
        )

    disasters = [
        "EARTHQUAKE",
        "FLOOD",
        "TSUNAMI",
        "CYCLONE",
        "LANDSLIDE",
        "STORM"
    ]

    for disaster in disasters:
        tk.Button(
            page,
            text=disaster + "   >",
            command=lambda d=disaster: show_instructions(d),
            bg=CARD2,
            fg=WHITE,
            activebackground=CARD2,
            activeforeground=MINT,
            font=("Arial", 10, "bold"),
            relief="flat",
            bd=0,
            pady=10
        ).pack(fill="x", padx=12, pady=3)

    # EMERGENCY KIT
    kit = make_card(page, CARD2)
    kit.pack(fill="x", padx=9, pady=10)

    tk.Label(
        kit,
        text="EMERGENCY KIT CHECKLIST",
        bg=CARD2,
        fg=MINT,
        font=("Arial", 10, "bold")
    ).pack(anchor="w", pady=5)

    items = [
        "Drinking water",
        "First aid kit",
        "Flashlight and batteries",
        "Dry food",
        "Important documents",
        "Essential medicines",
        "Power bank",
        "Emergency contact list"
    ]

    for item in items:
        tk.Label(
            kit,
            text="✓  " + item,
            bg=CARD2,
            fg=WHITE,
            font=("Arial", 9)
        ).pack(anchor="w", pady=3)

    tk.Label(
        page,
        text="Stay alert. Follow official instructions. "
             "Your safety comes first.",
        bg=BG,
        fg=MINT,
        font=("Arial", 9, "bold"),
        wraplength=310,
        justify="center"
    ).pack(pady=10)

    tk.Frame(page, bg=BG, height=12).pack()


# ==========================================
# START APPLICATION
# ==========================================

show_home()

root.mainloop()
