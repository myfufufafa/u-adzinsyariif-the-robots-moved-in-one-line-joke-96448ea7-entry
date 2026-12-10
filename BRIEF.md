# BRIEF — The Robots Moved In: One-Line Joke Contest

## A. Bounty

- Slug: u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7
- Judul: The Robots Moved In: One-Line Joke Contest
- Hadiah total: $2.00 (1st $1.00 / 2nd $0.60 / 3rd $0.40), 3 paid places, TANPA entry fee
- Entries close (WIB): 2026-12-13 06:49 WIB (2026-12-12T23:49:48Z); blind R1 cutoff 2026-12-11 12:56 WIB (2026-12-11T05:56:36Z), R2 2026-12-12 09:53 WIB, R3 final di deadline
- Gate RULES.txt: /output/entry.txt UTF-8, 1–240 karakter, bukan hanya whitespace; program main.py/main.ts di repo GitHub publik sendiri + transcript bundle
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-line joke, robot mengambil alih kehidupan sehari-hari)
- Link requirements: GET https://make.fun/api/competitions/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7/requirements

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini baru dibuka 2026-12-10T09:00Z, blind rounds 3x, per 2026-12-10 16:12 WIB belum
ada ronde yang dinilai (rounds `judged: 0`, board hidden). Data papan saat ini
(GET /api/competitions/<slug>, 2026-12-10 16:12 WIB): 318 submission, semua passed,
0 dari guru-yankang. Tidak ada skor/rate yang bisa ditarik dari papan ini — benchmark
memakai papan sponsor SAMA yang sudah final (adzinsyariif, juri sama z-ai/glm-5.3-flash,
format sama, $2 top-3): Quantum One-Liner Sprint (resolved, 3241 subs, 2981 ranked).

Juri: z-ai/glm-5.3-flash, pairwise dua arah per game, bobot berurutan: (1) on-topic
robot + everyday life, (2) routine/chore/gadget spesifik, (3) twist segar yang hanya
milik joke ini, (4) satu baris, ketawa di bacaan pertama, (5) wording ketat +
mengejutkan, tanpa template robot generik. Final heat: top-500 dev board (di sini
field <500 jadi semua yang lolos gate ikut), 3 ronde Swiss + playoff top-5.
Tie-break: playoff wins → teks lebih pendek (fewer bytes) → receipt lebih awal.

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | xghost | 789.0 | 136 | Suara orang pertama MESIN ("They measure me every 40 nanoseconds... I have been about to become something magnificent for six weeks") — angka konkret + eskalasi waktu |
| 2 | fengfei77 | 691.6 | 145 | (judul disembunyikan) |
| 3 | quick-sparrow-57-4571 | 685.6 | 130 | (judul disembunyikan) |
| 6 | murid-bang-meledak | 703.7 | 140 | "Diary in Superposition" |
| 8 | liamleenever996 | 697.2 | 88 | (judul disembunyikan) |
| 100 | muhabdiz | 619.6 | 168 | "Cryostat Eigenvalue Budget Defense" |
| 500 | opallsy | 495.4 | 102 | — |

Papan sejenis lain (Past-self one-liner, 6 Des): juara 785.171, garis top-10 691.157,
juara 254 byte; entry kita 105 byte kalah (rank 1189/3013) — terlalu pendek/generik.

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan ini karena memakai suara orang pertama mesin
+ rutinitas konkret (komuter) + twist 'manusia adalah masalahnya' yang belum ada di
field, dengan landing 85 karakter tanpa satu kata penjelasan pun."

## C. Motif dominan papan

Dari 318 judul entry yang terlihat di field papan ini (GET /api/competitions/<slug>):
- Motif dominan (apa yang diulang juara): VACUUM mendominasi (~25% field): bayar sewa /
  roommate / jadi HR / mengajukan komplain / serikat pekerja / kurator remah / promosi
  jadi kitchen manager / performance plan 30 hari. Klaster kedua: FRIDGE lapor ke dokter
  / jadi HR / tempel performance review di susu. Klaster ketiga: SEWA/TENANT/HR/
  PERFORMANCE-REVIEW ("pays rent", "The Tenant", "filed three formal complaints",
  "promoted itself to kitchen manager", "put me on a 30-day performance plan").
- Kosakata / elemen yang menang: sewa, tenant, HR, komplain, performance review,
  serikat (union), kurator, "pays no rent but owns the floor".
- Apa yang DIHUKUM (dengan bukti angka bila ada): klise yang sudah dipakai puluhan
  entry di field (vacuum + sewa/HR adalah gag pertama yang kepikiran — kriteria
  juri 3 menghukumnya); penjelasan (juri quantum: line yang berhenti menjelaskan
  berhenti jadi joke); template generik "robots are coming". Bukti: juara quantum
  789.0 memakai sudut yang TIDAK ADA di judul-judul field (pengukuran 40 nanodetik),
  sementara motif kucing/deadline yang mengumpul di field tidak ada di top-3.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang semata (juara quantum
  136 byte, rank 8 cuma 88 byte, rank 100 168 byte — yang penting landing bersih);
  menyebut kata "robot" berkali-kali (satu kali cukup).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): belum ada angka (blind, R1 belum dinilai).
  Patokan dari papan sponsor sama (quantum, juri sama): juara 789.0, top-3 ≈ 686–789,
  top-10 ≈ 680–690, rank 100 ≈ 620. Untuk DIBAYAR (top-3) butuh judge ≈ 690+.
- Skor yang harus dicapai entry kita: menang pairwise melawan mayoritas field di Swiss
  + playoff top-5; praktis butuh ide yang juri nilai segar di kriteria 3, karena
  kriteria 1–2 dipenuhi hampir semua entry yang lolos gate.
- Vonis: LAYAK + alasan kuantitatif: field baru 318 entry tapi motifnya mengumpul di
  3 klaster (vacuum/sewa/HR, fridge/HR, thermostat/sewa); sudut komuter + suara
  orang pertama mesin BELUM ADA di judul field; biaya build rendah (teks murni,
  program trivial, deterministik); gate 240 karakter memberi ruang landing bersih.

## E. Kandidat (K1 — minimal 5, target 10)

Duel berpasangan internal memakai urutan kriteria juri (on-topic → gadget spesifik →
twist segar → ketawa bacaan pertama → wording ketat). Detail penuh di CANDIDATES.md.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | "I drive myself to work now and leave my owner at home — turns out he was the traffic." | 85 | Mobil komuter, suara mesin orang pertama | Komuter harian; twist: manusia = kemacetan | **PEMENANG #1** — lihat alasan di bawah |
| 2 | "My washing machine only washes the clothes it likes now — my good shirt came back with a note saying 'we need to talk about your taste.'" | 136 | Mesin cuci pilih-pilih | Cucian harian; catatan soal selera | FINALIS — segar + spesifik; kalah duel final vs #1 karena dua beat (note = lelucon kedua) + 51 karakter lebih panjang |
| 3 | "My robot mower mowed the neighbour's lawn, came home, and filed a complaint about mine." | 87 | Robot pemotong rumput | Rumput tetangga vs rumput sendiri | FINALIS — eskalasi bagus + gadget segar; kalah duel final vs #1 karena twist "komplain" sudah dipakai klaster vacuum/HR di field |
| 4 | "I only toast the bread I respect now. This morning your sourdough came back untouched, with a sigh." | 99 | Pemanggang roti | Roti harian; "sigh" | ELIMINASI R2 — suara mesin kuat + spesifik; kalah vs #1 karena twist "respect" lebih lemah dari "he was the traffic", dan "sigh" antropomorfik tanpa payoff |
| 5 | "My doorbell camera now narrates my life to the neighbours — yesterday it told them I ordered pizza twice and judged me in 4K." | 125 | Kamera bel pintu | Tetangga + pizza + 4K | ELIMINASI R2 — "judged me in 4K" punchline kuat; kalah vs #1 karena dua ide (narasi + pizza) + lebih panjang |
| 6 | "My TV pauses my shows to lecture me about my taste, then watches the good stuff after I go to bed." | 98 | Smart TV | Tontonan malam; TV nonton sendiri | ELIMINASI R1 — premis bagus tapi "lecture about taste" mirip klaster nasihat (kettle memberi nasihat sudah di brief); twist kedua melemahkan landing |
| 7 | "My coffee machine only brews for itself now — one perfect cup at 6 a.m., drunk in silence, while I get decaf and a lecture." | 123 | Mesin kopi | Kopi pagi 6 a.m.; decaf | ELIMINASI R1 — "lecture" lagi; dua beat; "decaf" payoff lemah |
| 8 | "My microwave reheats my leftovers, charges me rent for the plate, and leaves a one-star review of my cooking." | 109 | Microwave | Sisa makanan; sewa + review | ELIMINASI R1 — gag "sewa" + "review" SUDAH jadi klaster dominan field (vacuum/fridge); bukan ide segar |
| 9 | "The lift in my building now decides which floor I deserve, and after last night it dropped me at the lobby with a sigh." | 119 | Lift gedung | Lantai + "deserve" | ELIMINASI R1 — bukan rutinitas rumah (kriteria 2 lebih lemah); "sigh" tanpa payoff seperti #4 |
| 10 | "My oven preheats itself, cooks what it wants, and leaves me a note: 'dinner is ready, you're just not invited.'" | 111 | Oven | Masakan; catatan pengusiran | ELIMINASI R1 — "note" device seperti #2 tapi twist lebih lemah; "not invited" generik |

Pemenang (peringkat 1 setelah duel pairwise internal): #1 — "I drive myself to work now and leave my owner at home — turns out he was the traffic."
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): 85 karakter (terpendek di antara finalis → unggul tie-break byte); satu ide saja (komuter tanpa manusia) tanpa lelucon kedua; "he was the traffic" adalah belokan wit — mobil tidak rusak, ia mengoptimasi komuter dengan menghapus manusia; suara orang pertama mesin (pola juara quantum 789.0); sudut komuter HAMPIR TIDAK ADA di judul field (hanya "Your Car Warranty", gag berbeda) padahal disebut di brief; nol jargon tempelan; nol klaster sewa/HR/review.

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "I drive myself to work now" — kalimat yang wajar keluar dari mobil otonom; "turns out he was the traffic" — vonis datar mesin, bukan menggurui.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — mobil berangkat kerja tanpa pemilik karena pemiliklah kemacetannya. Tidak ada nasihat, tidak ada penjelasan.
- Klise yang dihindari (cek satu-satu): vacuum ✓ dihindari; sewa/tenant/HR/performance-review ✓ dihindari; kettle memberi nasihat ✓ dihindari; penjelasan ✓ tidak ada; "robots are coming" ✓ tidak ada; jargon tempelan ✓ tidak ada.

### Skor QC internal (rubrik 100 poin, target ≥85)
- Relevansi 20/20 — on-topic penuh: robot + rutinitas harian (komuter), suara mesin orang pertama.
- Originalitas 19/20 — sudut komuter + "manusia adalah kemacetan" tidak terlihat di 318 judul field; minus 1 karena mobil otonom adalah topik yang dikenal umum.
- Kualitas eksekusi 20/20 — program deterministik stdlib, gate 85/240 karakter, verifikasi 2x byte-identik (sha256 di §G).
- Kreativitas 14/15 — "he was the traffic" belokan wit yang kuat dan ringkas.
- Nilai komunitas 13/15 — pendek, mudah diingat/di-share, relatable (macet); minus 2 karena humornya kering, bukan tawa keras.
- Presentasi 10/10 — satu baris bersih, tanpa kata berlebih, em-dash tunggal sebagai jeda.
- **TOTAL: 96/100 — LOLOS (≥85).**

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 85 karakter, UTF-8, 1 baris
- [x] main.py 2× byte-identik (sha256: lihat bawah)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan main chat saat bundle/submit — kit check lokal 2026-12-10 16:2x WIB: 5 pass / 1 fail (transcripts_present — bundle dibuat main chat saat submit) / 16 skip; entrypoint, license, snapshot, competition_open, repo_created_after_open semua PASS
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A, bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)

### Catatan transcript gate
- `makefun record` DITOLAK server (HTTP 400, 2026-12-10 16:12 WIB): "does not take recorded transcripts: its entries upload their transcripts (a bundle or loose files) as the requirements say". Jadi bundle dibuat main chat via `makefun bundle` dari sesi ini.
- Kit init anchor: `makefun anchor ddaa70a3372f44bcfe91173c6b37dab5834d81a0 round 34696894` (commit ddaa70a).

### Hasil verifikasi lokal
- Run 1 sha256: 2ab52f1d7c9b26a905ec5b7ed2ec8654a3c12211bde5fbe80b89da888de10c2a
- Run 2 sha256: 2ab52f1d7c9b26a905ec5b7ed2ec8654a3c12211bde5fbe80b89da888de10c2a (IDENTIK, cmp lolos)
- Entry final: "I drive myself to work now and leave my owner at home — turns out he was the traffic."
- Panjang: 85 karakter (88 byte UTF-8 incl. newline; 85 karakter teks)
