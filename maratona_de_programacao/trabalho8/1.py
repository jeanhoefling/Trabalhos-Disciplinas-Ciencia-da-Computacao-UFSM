SIEVE_SIZE = 1000000

bs = [True] * SIEVE_SIZE
primes = []

def sieve():
    bs[0] = bs[1] = False

    for i in range(2, SIEVE_SIZE):
        if bs[i]:
            primes.append(i)

            for j in range(i * i, SIEVE_SIZE, i):
                bs[j] = False


def isPrime(p):
    if p < SIEVE_SIZE:
        return bs[p]

    for prime in primes:
        if prime * prime > p:
            break

        if p % prime == 0:
            return False

    return True


sieve()



n = int(input())

if n % 2 == 0:
    l = h = n // 2
else:
    l = n // 2
    h = l + 1
while True:
    if ((not isPrime(l)) and (not(isPrime(h)))):
        print(f"{l} {h}")
        exit()
    l -= 1
    h += 1
