from flask import Flask, render_template, request

app = Flask(__name__)


def format_tl(value):
    formatted = f"{value:,.2f}"
    formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{formatted} TL"


@app.route("/", methods=["GET", "POST"])
def home():
    maas_sonuc = None
    arac_sonuc = None
    active_tab = "maas"

    maas_form = {
        "brut": "",
        "yemek": "",
        "yol": ""
    }

    arac_form = {
        "km": "",
        "tuketim": "",
        "yakit": "",
        "sigorta": "",
        "bakim": "",
        "mtv": ""
    }

    if request.method == "POST":
        form_tipi = request.form.get("form_type")

        if form_tipi == "maas":
            active_tab = "maas"

            maas_form["brut"] = request.form.get("brut", "")
            maas_form["yemek"] = request.form.get("yemek", "")
            maas_form["yol"] = request.form.get("yol", "")

            brut = float(request.form.get("brut", 0) or 0)
            yemek = float(request.form.get("yemek", 0) or 0)
            yol = float(request.form.get("yol", 0) or 0)

            sgk = brut * 0.14
            issizlik = brut * 0.01
            vergi_matrahi = brut - sgk - issizlik
            vergi = vergi_matrahi * 0.15

            toplam_kesinti = sgk + issizlik + vergi
            yan_haklar = yemek + yol
            net_maas = brut - toplam_kesinti + yan_haklar

            isveren_sgk = brut * 0.155
            isveren_maliyeti = brut + isveren_sgk + yemek + yol

            maas_sonuc = {
                "sgk": format_tl(sgk),
                "issizlik": format_tl(issizlik),
                "vergi": format_tl(vergi),
                "toplam_kesinti": format_tl(toplam_kesinti),
                "yan_haklar": format_tl(yan_haklar),
                "isveren_maliyeti": format_tl(isveren_maliyeti),
                "net_maas": format_tl(net_maas)
            }

        elif form_tipi == "arac":
            active_tab = "arac"

            arac_form["km"] = request.form.get("km", "")
            arac_form["tuketim"] = request.form.get("tuketim", "")
            arac_form["yakit"] = request.form.get("yakit", "")
            arac_form["sigorta"] = request.form.get("sigorta", "")
            arac_form["bakim"] = request.form.get("bakim", "")
            arac_form["mtv"] = request.form.get("mtv", "")

            km = float(request.form.get("km", 0) or 0)
            tuketim = float(request.form.get("tuketim", 0) or 0)
            yakit = float(request.form.get("yakit", 0) or 0)
            sigorta = float(request.form.get("sigorta", 0) or 0)
            bakim = float(request.form.get("bakim", 0) or 0)
            mtv = float(request.form.get("mtv", 0) or 0)

            aylik_yakit = (km / 100) * tuketim * yakit
            aylik_sigorta = sigorta / 12
            aylik_bakim = bakim / 12
            aylik_mtv = mtv / 12

            aylik_toplam = aylik_yakit + aylik_sigorta + aylik_bakim + aylik_mtv
            km_basi_maliyet = aylik_toplam / km if km > 0 else 0

            arac_sonuc = {
                "aylik_yakit": format_tl(aylik_yakit),
                "aylik_sigorta": format_tl(aylik_sigorta),
                "aylik_bakim": format_tl(aylik_bakim),
                "aylik_mtv": format_tl(aylik_mtv),
                "aylik_toplam": format_tl(aylik_toplam),
                "km_basi_maliyet": format_tl(km_basi_maliyet)
            }

    return render_template(
        "index.html",
        maas_sonuc=maas_sonuc,
        arac_sonuc=arac_sonuc,
        maas_form=maas_form,
        arac_form=arac_form,
        active_tab=active_tab
    )


if __name__ == "__main__":
    app.run(debug=True)