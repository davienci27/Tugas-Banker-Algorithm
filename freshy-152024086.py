def is_safe(processes, avail, max_need, allot):
    n = len(processes)
    m = len(avail)

    # Hitung Need
    need = [[max_need[i][j] - allot[i][j] for j in range(m)] for i in range(n)]

    finish = [False] * n
    safe_seq = []
    work = avail.copy()

    print("=== PROSES EKSEKUSI BANKER ===")

    while len(safe_seq) < n:
        found = False

        for i in range(n):
            if not finish[i]:
                print(f"\nProses P{i}:")
                print(f"Need: {need[i]}, Available: {work}")

                if all(need[i][j] <= work[j] for j in range(m)):
                    print("→ Bisa dieksekusi")

                    for j in range(m):
                        work[j] += allot[i][j]

                    safe_seq.append(i)
                    finish[i] = True
                    found = True

                    print(f"Resource setelah selesai: {work}")
                else:
                    print("→ Tidak bisa (menunggu resource)")

        if not found:
            print("\n❌ Tidak safe (deadlock)")
            return

    print("\n✅ SAFE STATE")
    print("Safe sequence:", safe_seq)


# Data
processes = [0,1,2,3,4]
avail = [3,3,2]

max_need = [
    [7,5,3],
    [3,2,2],
    [9,0,2],
    [2,2,2],
    [4,3,3]
]

allot = [
    [0,1,0],
    [2,0,0],
    [3,0,2],
    [2,1,1],
    [0,0,2]
]

is_safe(processes, avail, max_need, allot)