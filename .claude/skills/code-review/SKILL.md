---
name: code-review
description: Kod degisikliklerini guvenlik ve kalite acisindan inceler
user-invocable: true
allowed-tools: Read, Grep, Glob, Bash
---

Son yapilan degisiklikleri incele:

1. `git diff` ile degisiklikleri al
2. Her degisiklik icin sunlari kontrol et:
   - SQL injection riski var mi?
   - Hassas veri sizintisi var mi?
   - Input validasyonu yapilmis mi?
   - TypeScript tipleri tanimlanmis mi?
   - Hata yonetimi uygun mu?

3. Sonuclari su formatta raporla:
   - Kritik: Hemen duzeltilmeli
   - Uyari: Duzeltilmesi onerilir
   - Iyi: Standartlara uygun

4. Her bulgu icin dosya:satir numarasi ver
