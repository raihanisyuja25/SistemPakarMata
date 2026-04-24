def hitung_cf(gejala_input, aturan):
    cf_total = 0
    first = True

    for gejala, cf_pakar in aturan.items():
        cf_user = gejala_input.get(gejala, 0)

        if cf_user > 0:
            cf = cf_user * cf_pakar

            if first:
                cf_total = cf
                first = False
            else:
                cf_total = cf_total + cf * (1 - cf_total)

    return cf_total


def diagnosa_penyakit(rules, gejala_input):
    hasil = {}

    for penyakit, aturan in rules.items():
        hasil[penyakit] = hitung_cf(gejala_input, aturan)

    return hasil

