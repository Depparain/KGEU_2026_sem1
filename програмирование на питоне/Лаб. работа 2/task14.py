import os

def interleave_files(sa: str, sb: str, sc: str, sd: str):
    with open(sa, "r", encoding="utf-8") as fa, \
         open(sb, "r", encoding="utf-8") as fb, \
         open(sc, "r", encoding="utf-8") as fc:
        nums_a = fa.read().split()
        nums_b = fb.read().split()
        nums_c = fc.read().split()

    with open(sd, "w", encoding="utf-8") as fd:
        for a, b, c in zip(nums_a, nums_b, nums_c):
            fd.write(f"{a} {b} {c} ")

if __name__ == "__main__":
    fa, fb, fc, fd = "sa.txt", "sb.txt", "sc.txt", "sd.txt"
    with open(fa, "w", encoding="utf-8") as f: f.write("1 4 7")
    with open(fb, "w", encoding="utf-8") as f: f.write("2 5 8")
    with open(fc, "w", encoding="utf-8") as f: f.write("3 6 9 100 200")

    interleave_files(fa, fb, fc, fd)

    with open(fd, "r", encoding="utf-8") as f:
        print(f.read().strip())

    for p in [fa, fb, fc, fd]:
        if os.path.exists(p):
            os.remove(p)
