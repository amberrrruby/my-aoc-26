/**
g++ d2-cpp.cpp -o d2-cpp.exe -Wall -std=c++20 -O3 2> err.txt && d2-cpp.exe < d2-input.txt > OUT
g++ d2-cpp.cpp -o d2-cpp.exe -Wall -std=c++20 -O3 2> err.txt && d2-cpp.exe < test.txt > OUT
**/

#include <bits/stdc++.h>
using namespace std;
#define all(x) (x).begin(), (x).end()
using ll = long long;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);


	/**
	string s; cin >> s;
	int acc{ 0 };
	string tape = "roygbvroygbv";
	int curr_ptr{ 0 };
	for (char ch: s) {
		// cout << "[dbg] go to char: " << ch << endl;
		// cout << "[dbg] acc bef: " << acc << endl;
		curr_ptr++;
		acc++;
		while (tape[curr_ptr] != ch) {
			curr_ptr++;
			acc++;
		}
		// cout << "[dbg] acc aft: " << acc << endl;
		curr_ptr = curr_ptr >= 6 ? curr_ptr - 6 : curr_ptr;
	}
	cout << acc << endl;
	**/

	unordered_map<char, int> first_map {
		{'r', 0},
		{'v', 1},
		{'b', 2},
		{'g', 3},
		{'y', 4},
		{'o', 5},
	};
	unordered_map<char, int> inv_first_map {
		{0, 'r'},
		{1, 'v'},
		{2, 'b'},
		{3, 'g'},
		{4, 'y'},
		{5, 'o'},
	};
	unordered_map<char, int> ch_to_idx {
		{'r', 0},
		{'o', 1},
		{'y', 2},
		{'g', 3},
		{'b', 4},
		{'v', 5},
	};
	int steps[6][6] {
		{6, 1, 2, 3, 4, 5},
		{5, 6, 1, 2, 3, 4},
		{4, 5, 6, 1, 2, 3},
		{3, 4, 5, 6, 1, 2},
		{2, 3, 4, 5, 6, 1},
		{1, 2, 3, 4, 5, 6}
	};
	// rvbgyo

	// groovyyoyo
	// --> rvgyyyoooo
	// --> 6545665666 -> 36 + 15 + 4 = 55.
	int acc{ 0 };
	string s; cin >> s;
	vector<int> mapped(s.size());
	for (int i = 0; i < mapped.size(); i++) {
		mapped[i] = first_map[s[i]];
	}
	sort(all(mapped));
	for (int i = 0; i < mapped.size(); i++) {
		s[i] = inv_first_map[mapped[i]];
	}
	// cout << "aft sort and map: " << s << endl;
	char curr_state = 'r';
	for (char ch: s) {
		acc += steps[ch_to_idx[curr_state]][ch_to_idx[ch]];
		curr_state = ch;
	}
	cout << acc << endl;

	return 0;
}
