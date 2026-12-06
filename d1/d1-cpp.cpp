#include <bits/stdc++.h>
using namespace std;
#define all(x) (x).begin(), (x).end()
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

	// ifstream fin("./test.txt");
	ifstream fin("./d1-input.txt");

	int tmp;
	unordered_map<int, int> freqs;

	while (fin >> tmp) {
		if (!freqs.contains(tmp)) {
			freqs[tmp] = 1;
		} else {
			freqs[tmp]++;
		}
	}

	vector<pair<int, int>> freq_to_elmt;
	for (auto& [elmt, freq]: freqs) {
		freq_to_elmt.emplace_back(freq, elmt);
	}

	sort(all(freq_to_elmt));

	unsigned long long top_three_most_freq{ 1ULL };
	unsigned long long top_three_least_freq{ 1ULL };
	auto it_small = freq_to_elmt.begin();
	auto it_large = freq_to_elmt.rbegin();
	for (int i = 0; i < 3; i++) {
		top_three_most_freq *= it_large->second;
		top_three_least_freq *= it_small->second;
		it_small++;
		it_large++;
	}
	cout << "Top 3 most frequent: " << top_three_most_freq << endl;
	cout << "Top 3 least frequent: " << top_three_least_freq << endl;

	return 0;
}
