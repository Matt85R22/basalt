# 00 - Perche questo ramo e' inchiodato a v0.7.1

Ramo personale (`main-Matt` / `v0.7.1-pcie`): NON e' una fork da seguire per il codice upstream,
e' il puntatore della mia macchina alla **ultima versione che trasporta gli expert miss sulla PCIe
su GPU singola**. Rimossa di proposito in 0.7.2, changelog #1248: *"a batch round no longer sends
misses over PCIe on one card ... the pool now computes every miss"*. In 0.7.3 non esiste alcun knob
per riattivarla: tolta, non spenta.

## Perche a me serve quella via

Hardware: Ryzen 7 **5800X3D** (AM4, AVX2, DDR4) + RTX 5070 Ti. Il tuning upstream del CPU pool
degli expert punta su **AVX-512 + DDR5** (le macchine della community con i numeri grossi sono
tutte Ryzen 7000/9000). Su AVX2+DDR4 i kernel expert CPU sono il collo di bottiglia: calcolare
ogni miss sulla pool (comportamento 0.7.2+) e' peggio che spedirlo sulla PCIe. Con la 0.7.3 sulla
stessa macchina il divario e' risultato netto e la diagnosi ha escluso WDDM, config e formato pack.

Nota per chi legge: il guadagno storico "62-64 t/s" di ottobre NON era la via PCIe in sé da sola,
era il picco del profilo dentro il pack v1; l'aspettativa onesta su 0.7.1 col pack attuale e' di
recuperare **parte** del divario, non i 60.

## Decisione

- `main-Matt` punta a **v0.7.1** (commit `7f065b409`) + questo documento.
- Il 0.7.3 resta nel ramo `archive-main-Matt-073` del clone locale e nella storia di questo repo.
- Quotidiano: il mio motore consuetario locale, che su questa macchina vince comunque (piu t/s e
  meno carico CPU). Questo ramo serve a tenere viva e ricostruibile la configurazione "via PCIe"
  nel caso cambi qualcosa (hardware AM5, o un ripensamento upstream).

## Come ricostruire / rilanciare

- Build: `build-q4e.cmd` in radice (sm_120 bloccato, modello solo `qwen4exp`, peer Ada/Ampere OFF,
  nvcc CUDA 13.4, ~30 min). Il flag `/Zc:preprocessor` serve piu: fuso upstream dalla PR #14,
  presente gia in v0.7.1.
- I kernel AVX-512 per i K-quant GGUF esistono solo da 0.7.3: su 0.7.1 il percorso CPU resta AVX2
  anche su hardware nuovo.
- Pack modelli: non versionati in git (231 GB), si riscaricano dal repo pubblico.

*(documento registrato 14-12-2026)*
