import os
import webbrowser


class Produk:
    def __init__(self, ikon, nama, harga, stok):
        self.ikon = ikon
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def jadi_html(self):
        if self.stok > 0:
            status = f"Stok: {self.stok}"
        else:
            status = "Habis"
        mati = "disabled" if self.stok == 0 else ""
        harga = f"{self.harga:,}".replace(",", ".")
        return (f"<div class='produk'><div class='ikon'>{self.ikon}</div><h3>{self.nama}</h3>"
                f"<p><b>Rp{harga}</b></p><p>{status}</p>"
                f"<button class='beli' data-nama='{self.nama}' "
                f"data-harga='{self.harga}' data-stok='{self.stok}' {mati}>"
                f"Tambah</button></div>\n")


daftar_produk = [
    
    Produk('<img src="1.jpg" alt="Makanan bolt">', "Makanan kucing Bolt 1 kg", 19500, 20),
    Produk('<img src="2.jpg" alt="Cat Choize">', "Cat Choize 1 KG Fresh Pack Makanan Kucing", 36500, 20),
    Produk('<img src="3.jpg" alt="Excel cat ">', "Excel cat food 500gr makanan kucing", 14500, 50),
    Produk('<img src="4.jpg" alt="Makanan Kering">', "Makanan Kucing Kering Felibite Adult Kitten Dry Cat Food Fresh Pack 500 Gram", 13000, 15),
    Produk('<img src="5.jpg" alt="Ori cat adult">', "Ori cat adult 800gr oricat makanan kering kucing", 22000, 8),
    Produk('<img src="6.jpg" alt="Whiskas Mackerel">', "Whiskas Adult Mackerel Flavour 480gr ", 35000, 12),
    Produk('<img src="7.jpg" alt="Joss Cat Food">', "Makanan Kucing murah Joss Cat Food 1kg Rasa Ikan Tuna Makanan Kucing Dewasa", 18000, 30),
    Produk('<img src="8.jpg" alt="Life Cat Pouch Kitten ">', "Life Cat Pouch Kitten Makanan Kucing Basah 85gr", 6500, 20),
    Produk('<img src="9.jpg" alt="Whiskas Kucing Basah Adult">', "Whiskas 80 Gr Makanan Kucing Basah Adult", 38000, 18),
    Produk('<img src="10.jpg" alt="Me-O Tuna">', "Me-O Tuna Adult Makanan Kucing Basah Kaleng 400 Gram", 20500, 20),
]


def urutkan_harga(daftar):
    data = daftar.copy()
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if data[j].harga > data[j + 1].harga:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


BAGIAN_ORDER = r"""
<div class="order" id="order">
<h2>Keranjang</h2>
<div id="daftar"></div>
<input id="nama" placeholder="Nama Anda">
<textarea id="alamat" placeholder="Alamat lengkap"></textarea>
<select id="ongkir">
<option value="">-- Pilih pengiriman --</option>
<option value="0">Ambil di toko (Rp0)</option>
<option value="10000">Dalam kota (Rp10.000)</option>
<option value="20000">Luar kota, satu provinsi (Rp20.000)</option>
<option value="35000">Luar provinsi (Rp35.000)</option>
</select>
<textarea id="catatan" placeholder="Pesan tambahan (bebas diisi)"></textarea>
<p id="rincian"></p>
<button id="pesan">Order via WhatsApp</button>
</div>
<script>
const NOMOR_WA = "6281234567890";
const SALAM = "Halo Zuliana Pakan, saya mau order:";
const keranjang = {};

function el(id) { return document.getElementById(id); }
function rupiah(n) { return "Rp" + n.toLocaleString("id-ID"); }

function hitung() {
  let subtotal = 0;
  for (const nama in keranjang) {
    subtotal += keranjang[nama].harga * keranjang[nama].jumlah;
  }
  const ongkir = Number(el("ongkir").value);
  return { subtotal: subtotal, ongkir: ongkir, total: subtotal + ongkir };
}

function tampilkan() {
  el("daftar").innerHTML = "";
  for (const nama in keranjang) {
    const baris = document.createElement("p");
    baris.textContent = nama + " x" + keranjang[nama].jumlah + " ";
    const kurang = document.createElement("button");
    kurang.textContent = "Kurangi";
    kurang.onclick = function () {
      keranjang[nama].jumlah--;
      if (keranjang[nama].jumlah === 0) delete keranjang[nama];
      tampilkan();
    };
    baris.appendChild(kurang);
    el("daftar").appendChild(baris);
  }
  let jumlah = 0;
  for (const nama in keranjang) jumlah += keranjang[nama].jumlah;
  el("jumlah").textContent = jumlah;
  const h = hitung();
  el("rincian").innerHTML = "Subtotal: " + rupiah(h.subtotal) + "<br>Ongkir: " +
    rupiah(h.ongkir) + "<br><b>Total: " + rupiah(h.total) + "</b>";
}

document.querySelectorAll(".beli").forEach(function (tombol) {
  tombol.onclick = function () {
    const d = tombol.dataset;
    if (!keranjang[d.nama]) keranjang[d.nama] = { harga: Number(d.harga), jumlah: 0 };
    if (keranjang[d.nama].jumlah < Number(d.stok)) keranjang[d.nama].jumlah++;
    else alert("Stok tidak cukup");
    tampilkan();
  };
});

el("ongkir").onchange = tampilkan;

el("pesan").onclick = function () {
  const nama = el("nama").value.trim();
  const alamat = el("alamat").value.trim();
  if (Object.keys(keranjang).length === 0) return alert("Keranjang masih kosong");
  if (!nama || !alamat || el("ongkir").value === "") {
    return alert("Isi nama, alamat, dan pengiriman dulu");
  }
  let teks = SALAM + "\n";
  for (const barang in keranjang) {
    teks += "- " + barang + " x" + keranjang[barang].jumlah + "\n";
  }
  const h = hitung();
  teks += "Subtotal: " + rupiah(h.subtotal) + "\nOngkir: " + rupiah(h.ongkir) +
    "\nTotal: " + rupiah(h.total) + "\n\nNama: " + nama + "\nAlamat: " + alamat +
    "\nCatatan: " + (el("catatan").value.trim() || "-");
  window.open("https://wa.me/" + NOMOR_WA + "?text=" + encodeURIComponent(teks), "_blank");
};

tampilkan();
</script>
"""



def buat_website(daftar):
    with open("index.html", "w", encoding="utf-8") as berkas:
        berkas.write("""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Zuliana Pakan</title>
<style>
:root { --biru: #2f49d1; --kuning: #ffcb3d; --teks: #17224d; --garis: #dfe4fa; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body { font-family: system-ui, sans-serif; background: #f3f6ff; color: var(--teks); line-height: 1.5; }
nav { position: sticky; top: 0; display: flex; justify-content: space-between; align-items: center; padding: 14px 6%; background: white; border-bottom: 1px solid var(--garis); }
nav a { background: var(--kuning); color: var(--teks); text-decoration: none; font-weight: 700; padding: 8px 16px; border-radius: 99px; }
header { background: var(--biru); color: white; text-align: center; padding: 56px 20px; }
header h1 { font-size: clamp(2rem, 6vw, 3.2rem); line-height: 1.15; }
.toko { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 18px; max-width: 1100px; margin: 32px auto; padding: 0 16px; }
.produk { display: flex; flex-direction: column; gap: 6px; background: white; border: 1px solid var(--garis); border-radius: 18px; padding: 16px; transition: transform .2s, box-shadow .2s; }
.produk:hover { transform: translateY(-4px); box-shadow: 0 12px 24px #2f49d122; }
.ikon { aspect-ratio: 1 / 1; background: white; border: 1px solid var(--garis); border-radius: 12px; padding: 10px; overflow: hidden; }
.ikon img { display: block; width: 100%; height: 100%; object-fit: contain; }
.produk h3 { font-size: 1rem; }
.produk b { color: var(--biru); font-size: 1.2rem; }
.produk button { margin-top: auto; }
.order { background: white; border: 1px solid var(--garis); border-radius: 18px; padding: 24px; max-width: 520px; margin: 40px auto; scroll-margin-top: 80px; }
input, select, textarea { width: 100%; font: inherit; padding: 11px; margin-bottom: 12px; border: 1px solid var(--garis); border-radius: 10px; }
#daftar p { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
#rincian { border-top: 2px dashed var(--garis); padding: 12px 0; }
button { font: inherit; font-weight: 700; padding: 9px 16px; border: 0; border-radius: 10px; background: var(--kuning); color: var(--teks); cursor: pointer; }
button:disabled { opacity: .4; cursor: not-allowed; }
#pesan { width: 100%; background: #137a43; color: white; }
.logo-store { height: 40px; vertical-align: middle; margin-right: 8px; }
</style>
</head>
<body>
<nav>
  <strong><img src="logo-store.jpg" alt="Zuliana Pakan" class="logo-store"> Zuliana Pakan</strong>
  <a href="#order">Keranjang (<span id="jumlah">0</span>)</a>
</nav>
<header><h1>Manjakan anabulmu</h1><p>Makanan, mainan, dan perlengkapan kucing</p></header>
<div class="toko">
""")
        for produk in daftar:
            berkas.write(produk.jadi_html())
        berkas.write("</div>\n" + BAGIAN_ORDER + "</body>\n</html>\n")
    print("index.html sudah dibuat. Buka dengan browser.")



buat_website(urutkan_harga(daftar_produk))
webbrowser.open("file://" + os.path.abspath("index.html"))
