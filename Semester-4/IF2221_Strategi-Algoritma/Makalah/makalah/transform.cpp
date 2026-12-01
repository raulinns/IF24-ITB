#include <iostream>
#include <fstream>
#include <vector>
#include <chrono>
#include <random>
#include <iomanip>
#include <string>
#include <climits>

using TSPMatrix = std::vector<std::vector<int>>;

// -1 = dinding, 1 = pellet, >1 = bobot lorong
using PacManMatrix = std::vector<std::vector<int>>;

PacManMatrix reduce(const TSPMatrix& W) {
    int n = W.size();
    int m = 2 * n - 1;  // ukuran matriks labirin

    // Tahap 1: Inisialisasi semua sel sebagai dinding (-1) -> O(n^2)
    PacManMatrix M(m, std::vector<int>(m, -1));

    // Tahap 2: Tempatkan pellet pada diagonal genap -> O(n)
    for (int i = 0; i < n; i++) {
        M[2 * i][2 * i] = 1;
    }

    // Tahap 3: Tempatkan bobot lorong dari matriks TSP -> O(n^2)
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (i != j && W[i][j] != -1) {
                M[2 * i][2 * j] = W[i][j];
            }
        }
    }

    return M;
}

//  Bobot seragam dalam [1, maxWeight], graf simetris
TSPMatrix generateTSP(int n, int maxWeight = 1000, unsigned seed = 42) {
    std::mt19937 rng(seed);
    std::uniform_int_distribution<int> dist(1, maxWeight);

    TSPMatrix W(n, std::vector<int>(n, -1));
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            int w = dist(rng);
            W[i][j] = w;
            W[j][i] = w;
        }
    }
    return W;
}

void printMatrix(const std::vector<std::vector<int>>& M, const std::string& label) {
    int rows = M.size();
    int cols = M[0].size();
    std::cout << label << " [" << rows << " x " << cols << "]:\n";
    for (auto& row : M) {
        for (int v : row) {
            if (v == -1)
                std::cout << std::setw(5) << ".";
            else
                std::cout << std::setw(5) << v;
        }
        std::cout << "\n";
    }
    std::cout << "\n";
}

void runFromFile(const std::string& inputFile, const std::string& outputFile) {
    std::ifstream fin(inputFile);
    if (!fin) {
        std::cerr << "Error: tidak dapat membuka file " << inputFile << "\n";
        return;
    }

    int n;
    fin >> n;
    TSPMatrix W(n, std::vector<int>(n));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            fin >> W[i][j];
    fin.close();

    auto start = std::chrono::high_resolution_clock::now();
    PacManMatrix M = reduce(W);
    auto end   = std::chrono::high_resolution_clock::now();

    double ms = std::chrono::duration<double, std::milli>(end - start).count();
    std::cout << "N = " << n << ", Waktu reduksi: " << ms << " ms\n";

    std::ofstream fout(outputFile);
    int m = M.size();
    fout << m << " " << m << "\n";
    for (auto& row : M) {
        for (int i = 0; i < (int)row.size(); i++) {
            fout << row[i];
            if (i + 1 < (int)row.size()) fout << " ";
        }
        fout << "\n";
    }
    fout.close();
    std::cout << "Hasil labirin ditulis ke " << outputFile << "\n";
}

void runBenchmark() {
    std::vector<int> sizes = {10, 50, 100, 200, 300, 500, 750, 1000};
    int repeat = 5;

    std::cout << std::left
              << std::setw(8)  << "N"
              << std::setw(16) << "Ukuran M"
              << std::setw(16) << "Waktu (ms)"
              << std::setw(20) << "T(N)/N^2 (x1e-6)"
              << "\n";
    std::cout << std::string(60, '-') << "\n";

    for (int n : sizes) {
        double total = 0.0;
        for (int r = 0; r < repeat; r++) {
            TSPMatrix W = generateTSP(n, 1000, r);
            auto t1 = std::chrono::high_resolution_clock::now();
            PacManMatrix M = reduce(W);
            auto t2 = std::chrono::high_resolution_clock::now();
            total += std::chrono::duration<double, std::milli>(t2 - t1).count();
        }
        double avg = total / repeat;
        int m = 2 * n - 1;
        double ratio = avg / ((double)n * n) * 1e6;

        std::cout << std::left
                  << std::setw(8)  << n
                  << std::setw(16) << (std::to_string(m) + "x" + std::to_string(m))
                  << std::setw(16) << std::fixed << std::setprecision(3) << avg
                  << std::setw(20) << std::fixed << std::setprecision(3) << ratio
                  << "\n";
    }
}

int main(int argc, char* argv[]) {
    std::cout << "=== Transformator TSP -> Pac-Man Routing ===\n\n";

    if (argc == 3) {
        // Mode file: ./transform input.txt output.txt
        runFromFile(argv[1], argv[2]);
    } else if (argc == 2 && std::string(argv[1]) == "--demo") {
        // Mode demo: tampilkan contoh kecil n=4
        std::cout << "-- Demo untuk n = 4 --\n\n";
        TSPMatrix W = generateTSP(4, 20, 0);
        printMatrix(W, "Matriks TSP W (Das Sein)");
        PacManMatrix M = reduce(W);
        printMatrix(M, "Matriks Labirin M (Das Sollen)");
    } else {
        // Mode benchmark default
        std::cout << "-- Mode Benchmark (ulang 5x per N) --\n\n";
        runBenchmark();
        std::cout << "\nPenggunaan:\n";
        std::cout << "  ./transform input.txt output.txt   (reduksi dari file)\n";
        std::cout << "  ./transform --demo                 (contoh kecil n=4)\n";
    }

    return 0;
}
