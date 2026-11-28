"""Hafta 2 / Perşembe: async temelleri.

Her deney kendi fonksiyonunda, kendi süresini ölçüyor.
Çalıştır: uv run week-02/async_drills.py
"""

import asyncio
import time


# --- Sahte çağrılar --------------------------------------------------------


async def fake_llm_call(name: str, seconds: float) -> str:
    """Ağ isteği gibi bekler, sonra sonuç döndürür. Sırayı event loop'a bırakır."""
    await asyncio.sleep(seconds)
    return f"{name} bitti"


async def fake_failing_call(name: str, seconds: float) -> str:
    """Bekler, sonra hata fırlatır. Hatayı YAKALAMAZ, o iş çağıranın."""
    await asyncio.sleep(seconds)
    raise ValueError(f"{name} patladı")


async def fake_blocking_call(name: str, seconds: float) -> str:
    """time.sleep sırayı hiç bırakmaz: bu sırada event loop donar."""
    time.sleep(seconds)
    return f"{name} bitti"


def report(title: str, result: object, start: float) -> None:
    """Deneyin adını, sonucunu ve süresini tek satırda basar."""
    print(f"{title:<16} {time.perf_counter() - start:.1f} sn  {result}")


# --- Deneyler --------------------------------------------------------------


async def sequential() -> None:
    """Her await bir öncekinin bitmesini bekler. Beklenen: ~3 sn."""
    start = time.perf_counter()
    a = await fake_llm_call("A", 1)
    b = await fake_llm_call("B", 1)
    c = await fake_llm_call("C", 1)
    report("1. sıralı", [a, b, c], start)


async def concurrent() -> None:
    """gather ≈ Promise.all. Üçü aynı anda bekler. Beklenen: ~1 sn."""
    start = time.perf_counter()
    result = await asyncio.gather(
        fake_llm_call("A", 1),
        fake_llm_call("B", 1),
        fake_llm_call("C", 1),
    )
    report("2. gather", result, start)


async def lazy_trap() -> None:
    """JS refleksi: çağırmak başlatmak değildir. Beklenen: ~3 sn (sessizce sıralı)."""
    start = time.perf_counter()
    ca = fake_llm_call("A", 1)  # sadece tarif, hiçbir şey başlamadı
    cb = fake_llm_call("B", 1)
    cc = fake_llm_call("C", 1)
    a = await ca  # A şimdi başlıyor
    b = await cb  # B ancak şimdi başlıyor
    c = await cc
    report("3. tuzak", [a, b, c], start)


async def with_tasks() -> None:
    """create_task tarifi hemen aşçıya verir. Beklenen: ~1 sn."""
    start = time.perf_counter()
    ta = asyncio.create_task(fake_llm_call("A", 1))
    tb = asyncio.create_task(fake_llm_call("B", 1))
    tc = asyncio.create_task(fake_llm_call("C", 1))
    a = await ta  # beklerken B ve C de çalışıyor
    b = await tb  # zaten bitmiş
    c = await tc  # zaten bitmiş
    report("4. create_task", [a, b, c], start)


async def blocking_sleep() -> None:
    """await yoksa paralellik yok: gather bile kurtarmaz. Beklenen: ~3 sn."""
    start = time.perf_counter()
    result = await asyncio.gather(
        fake_blocking_call("A", 1),
        fake_blocking_call("B", 1),
        fake_blocking_call("C", 1),
    )
    report("5. bloklama", result, start)


async def gather_plain() -> None:
    """Promise.all gibi: tek hata tüm sonucu düşürür, A ve C'nin sonucu kaybolur."""
    start = time.perf_counter()
    try:
        result = await asyncio.gather(
            fake_llm_call("A", 1),
            fake_failing_call("B", 1),
            fake_llm_call("C", 1),
        )
        report("6. düz gather", result, start)  # bu satıra hiç gelinmez
    except ValueError as e:  # yakalama, ne yapacağını bilen yerde
        report("6. düz gather", f"Yakalandı: {e}", start)


async def gather_settled() -> None:
    """Promise.allSettled gibi: hatalar listede veri olarak döner."""
    start = time.perf_counter()
    results = await asyncio.gather(
        fake_llm_call("A", 1),
        fake_failing_call("B", 1),
        fake_llm_call("C", 1),
        return_exceptions=True,
    )
    report("7. allSettled", results, start)

    for item in results:
        if isinstance(item, Exception):  # JS: item instanceof Error
            print(f"   ❌ {item}")
        else:
            print(f"   ✅ {item}")


async def main() -> None:
    await sequential()
    await concurrent()
    await lazy_trap()
    await with_tasks()
    await blocking_sleep()
    await gather_plain()
    await gather_settled()


asyncio.run(main())
