# ir-case-timeline-correlator
CI
# ir-case-timeline-correlator

Farklı log kaynaklarından gelen olayları UTC zaman sırasına göre birleştirip Markdown rapor üretir.

## Kurulum ve Çalıştırma
```bash

pip install -r requirements.txt
python correlator.py --input samples/sample_data.json --config config/rules.json
pytest -v

#### `config/rules.json`
```json
{
  "title": "Olay Müdahale Zaman Çizelgesi (UTC)",
  "highlight_keywords": [
    "başarısız",
    "failed",
    "privilege",
    "exfiltration",
    "dış ip"
  ]
}
