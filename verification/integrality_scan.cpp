#include <gmpxx.h>

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <map>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

namespace {

std::string rational_to_string(const mpq_class& x) {
    if (x.get_den() == 1) {
        return x.get_num().get_str();
    }
    return x.get_num().get_str() + "/" + x.get_den().get_str();
}

std::string factorization_string(int n, const std::vector<int>& spf) {
    std::ostringstream out;
    bool first = true;
    while (n > 1) {
        const int p = spf[n];
        int a = 0;
        while (n % p == 0) {
            n /= p;
            ++a;
        }
        if (!first) out << " * ";
        out << p << "^" << a;
        first = false;
    }
    return out.str();
}

void json_escape_and_print(const std::string& s) {
    std::cout << '"';
    for (const char ch : s) {
        switch (ch) {
            case '\\': std::cout << "\\\\"; break;
            case '"': std::cout << "\\\""; break;
            case '\n': std::cout << "\\n"; break;
            case '\r': std::cout << "\\r"; break;
            case '\t': std::cout << "\\t"; break;
            default: std::cout << ch;
        }
    }
    std::cout << '"';
}

}  // namespace

int main(int argc, char** argv) {
    int limit = 1'000'000;
    if (argc >= 2) {
        try {
            limit = std::stoi(argv[1]);
        } catch (...) {
            std::cerr << "Invalid limit\n";
            return 2;
        }
    }
    if (limit < 2) {
        std::cerr << "Limit must be at least 2\n";
        return 2;
    }

    const auto started = std::chrono::steady_clock::now();

    // Linear sieve: Euler phi and smallest prime factors.
    std::vector<int> phi(limit + 1, 0);
    std::vector<int> spf(limit + 1, 0);
    std::vector<int> primes;
    phi[1] = 1;
    for (int i = 2; i <= limit; ++i) {
        if (spf[i] == 0) {
            spf[i] = i;
            phi[i] = i - 1;
            primes.push_back(i);
        }
        for (const int p : primes) {
            const std::int64_t v = static_cast<std::int64_t>(i) * p;
            if (v > limit) break;
            spf[static_cast<int>(v)] = p;
            if (i % p == 0) {
                phi[static_cast<int>(v)] = phi[i] * p;
                break;
            }
            phi[static_cast<int>(v)] = phi[i] * (p - 1);
        }
    }

    std::vector<unsigned char> is_prime_power(limit + 1, 0);
    for (const int p : primes) {
        std::int64_t power = p;
        while (power <= limit) {
            is_prime_power[static_cast<int>(power)] = 1;
            if (power > limit / p) break;
            power *= p;
        }
    }

    // accum[n] = sum_{1<d<n, d|n} phi(d) a(d).
    // Processing n increasingly permits a divisor-sieve update after a(n)
    // has been computed. All decisions use canonical GMP rationals.
    std::vector<mpq_class> accum(static_cast<std::size_t>(limit) + 1);
    std::map<int, std::string> selected_examples;
    const std::vector<int> example_indices{6, 12, 36, 72, 360};

    std::uint64_t integer_count = 0;
    std::uint64_t prime_power_count = 0;
    std::vector<std::pair<int, std::string>> counterexamples;

    for (int n = 2; n <= limit; ++n) {
        if (is_prime_power[n]) ++prime_power_count;

        mpq_class value = accum[n] + n;
        value /= (n - phi[n]);
        value.canonicalize();

        if (std::binary_search(example_indices.begin(), example_indices.end(), n)) {
            selected_examples[n] = rational_to_string(value);
        }

        if (value.get_den() == 1) {
            ++integer_count;
            if (!is_prime_power[n]) {
                counterexamples.emplace_back(n, factorization_string(n, spf));
            }
        }

        const mpq_class weighted = value * phi[n];
        for (int multiple = n + n; multiple <= limit; multiple += n) {
            accum[multiple] += weighted;
        }
    }

    const auto finished = std::chrono::steady_clock::now();
    const double elapsed = std::chrono::duration<double>(finished - started).count();

    std::cout << "{\n";
    std::cout << "  \"engine\": \"C++17 / GMP mpq_class\",\n";
    std::cout << "  \"exact_arithmetic\": true,\n";
    std::cout << "  \"limit\": " << limit << ",\n";
    std::cout << "  \"integer_count\": " << integer_count << ",\n";
    std::cout << "  \"prime_power_count\": " << prime_power_count << ",\n";
    std::cout << "  \"integer_count_equals_prime_power_count\": "
              << ((integer_count == prime_power_count) ? "true" : "false") << ",\n";
    std::cout << "  \"non_prime_power_integer_values\": [";
    for (std::size_t i = 0; i < counterexamples.size(); ++i) {
        if (i) std::cout << ',';
        std::cout << "{\"n\":" << counterexamples[i].first << ",\"factorization\":";
        json_escape_and_print(counterexamples[i].second);
        std::cout << '}';
    }
    std::cout << "],\n";
    std::cout << "  \"examples\": {";
    bool first = true;
    for (const auto& [n, value] : selected_examples) {
        if (!first) std::cout << ',';
        std::cout << "\n    \"" << n << "\": ";
        json_escape_and_print(value);
        first = false;
    }
    if (!selected_examples.empty()) std::cout << '\n';
    std::cout << "  },\n";
    std::cout << "  \"elapsed_seconds\": " << elapsed << "\n";
    std::cout << "}\n";

    return counterexamples.empty() && integer_count == prime_power_count ? 0 : 1;
}
