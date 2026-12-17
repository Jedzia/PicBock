import datetime

# --- KONFIGURATION ---
letzte_periode = datetime.date(2026, 12, 1)  # 1. Tag der letzten Periode
kuerzester_zyklus = 26                       # Kürzester Zyklus (6-12 Monate)
laengster_zyklus = 30                        # Längster Zyklus (6-12 Monate)
ausgabe_datei = "knaus_ogino.celx"


def berechne_knaus_ogino(start_datum, min_zyklus, max_zyklus):
    """Berechnet Beginn und Ende der fruchtbaren Phase nach Knaus-Ogino."""
    erster_tag = start_datum + datetime.timedelta(days=(min_zyklus - 18 - 1))
    letzter_tag = start_datum + datetime.timedelta(days=(max_zyklus - 11 - 1))
    return erster_tag, letzter_tag


def erstelle_celx_skript(start_dt, ende_dt, dateiname):
    """Generiert ein natives Celestia Lua-Skript (.celx)."""
    # Celestia nutzt UTC-Zeitstrings im Format "YYYY MM DD HH:MM:SS"
    start_str = start_dt.strftime("%Y %m %d 22:00:00")
    ende_str = ende_dt.strftime("%Y %m %d 22:00:00")

    start_anzeige = start_dt.strftime("%d.%m.%Y")
    ende_anzeige = ende_dt.strftime("%d.%m.%Y")

    celx_code = f"""-- Automatisch generiertes Celestia-Skript (Knaus-Ogino)
celestia:settimescale(0) -- Zeit anhalten

-- Mond auswählen und anfliegen
moon = celestia:find("Sol/Earth/Moon")
celestia:select(moon)
celestia:goto(moon, 2)
wait(2.5)

-- 1. Beginn der fruchtbaren Tage
jd_start = celestia:utctotdb({start_dt.year}, {start_dt.month}, {start_dt.day}, 22, 0, 0)
celestia:settime(jd_start)
celestia:flash("Knaus-Ogino: Beginn fruchtbare Tage ({start_anzeige})", 5)
wait(5.5)

-- 2. Ende der fruchtbaren Tage
jd_ende = celestia:utctotdb({ende_dt.year}, {ende_dt.month}, {ende_dt.day}, 22, 0, 0)
celestia:settime(jd_ende)
celestia:flash("Knaus-Ogino: Ende fruchtbare Tage ({ende_anzeige})", 5)
wait(5.5)

celestia:flash("Simulation beendet.", 3)
"""
    with open(dateiname, "w", encoding="utf-8") as f:
        f.write(celx_code)


if __name__ == "__main__":
    start_fruchtbar, ende_fruchtbar = berechne_knaus_ogino(
        letzte_periode, kuerzester_zyklus, laengster_zyklus
    )
    erstelle_celx_skript(start_fruchtbar, ende_fruchtbar, ausgabe_datei)
    print(f"Celestia-Skript '{ausgabe_datei}' erfolgreich erstellt!")
    print(f"Zeitraum: {start_fruchtbar.strftime('%d.%m.%Y')} bis {ende_fruchtbar.strftime('%d.%m.%Y')}")
