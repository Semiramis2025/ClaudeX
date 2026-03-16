---
name: code-review
description: Kod değişikliklerini güvenlik ve kalite açısından inceler
user-invocable: true
allowed-tools: Read, Grep, Glob, Bash
---

Son yapılan değişiklikleri incele:

1. `git diff` ile değişiklikleri al
2. Her değişiklik için şunları kontrol et:
   - SQL injection riski var mı?
   - Hassas veri sızıntısı var mı?
   - Input validasyonu yapılmış mı?
   - Type hint'ler eklenmiş mi?
   - Hata yönetimi uygun mu?

3. Sonuçları şu formatta raporla:
   - Kritik: Hemen düzeltilmeli
   - Uyarı: Düzeltilmesi önerilir
   - Iyi: Standartlara uygun

4. Her bulgu için dosya:satir numarasi ver
