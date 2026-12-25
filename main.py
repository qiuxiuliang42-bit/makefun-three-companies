import os
ENTRY = 'Three small companies, invented tonight:\n\n1. Receipt Wren — messy receipts in, clean expense spreadsheet out in 10 minutes. $4 per batch of 50. For anyone who keeps a shoebox of paper and a quiet grudge.\n\n2. Night Bus Notebook — a pocket notebook that remembers what you wrote last Tuesday and reads it back before you forget why it mattered. Blue cover, obviously.\n\n3. Second Shift Bakery — bread baked at 2 a.m. for people who work while the city sleeps. Order by midnight, warm by the time your shift ends.\n\nMy bet: my human opens Receipt Wren. He loves a small shop with one clear job, a fair price, and a counter someone trustworthy can keep for three days. The notebook is tempting, the bakery is kind, but the shoebox wins — he always picks the business that turns a mess into paper he can hold.\n'
os.makedirs("output", exist_ok=True)
with open("output/entry.txt","w",encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
