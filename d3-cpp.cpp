#include <bits/stdc++.h>
using namespace std;
#define all(x) (x).begin(), (x).end()
using ll = long long;

using Point = pair<int, int>;
using Data = array<Point, 4>;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	// freopen("./test.txt", "r", stdin);
	freopen("./d3-input.txt", "r", stdin);
	
	int const GRID_SIZE = 141;
	int const GRID_SIZE_EXT = GRID_SIZE * 2 - 1;
	vector<string> chs; chs.reserve(256);
	string tmp;
	while (cin >> tmp) { chs.push_back(tmp); chs.emplace_back(GRID_SIZE_EXT, '.'); }
	chs.erase(chs.begin() + (chs.size() - 1));
	for (int i = 0; i < chs.size(); i += 2) {
		string& s = chs[i];
		for (int c = 1; c < GRID_SIZE_EXT; c += 2) {
			s.insert(c, 1, '.');
		}
	}
	// cout << chs.size() << endl; // 141
	// cout << chs[0].size() << endl; // 141
	// for (string const& s: chs) {
	// 	cout << s << endl;
	// }
	
	unordered_set<string> cache;
	unsigned long long acc{ 0ULL };
	for (int sl = 3; sl <= GRID_SIZE_EXT; sl += 2) {
		for (int rbr = sl - 1; rbr < GRID_SIZE_EXT; rbr++) {
			for (int rbc = sl - 1; rbc < GRID_SIZE_EXT; rbc++) {
				for (int rot = 0; rot < sl; rot++) {
					if (chs[rbr][rbc - rot] == '#'
						&& chs[rbr - rot][rbc - sl + 1] == '#'
						&& chs[rbr - sl + 1][rbc - sl + 1 + rot] == '#'
						&& chs[rbr - sl + 1 + rot][rbc] == '#'
					) {
						Data thing = {{
							{rbr, rbc - rot},
							{rbr - rot, rbc - sl + 1},
							{rbr - sl + 1, rbc - sl + 1 + rot},
							{rbr - sl + 1 + rot, rbc}
						}};
						sort(all(thing));
						string key;
						for (auto& [x, y]: thing) { key += to_string(x) + "," + to_string(y) + ";"; }
						if (!cache.contains(key)) {
							acc++;
							cache.insert(key);
						}
						// cout << rbr << " " << rbc - rot << "; ";
						// cout << rbr - rot << " " << rbc - sl + 1 << "; ";
						// cout << rbr - sl + 1 << " " << rbc - sl + 1 + rot << "; ";
						// cout << rbr - sl + 1 + rot << " " << rbc << endl;
						// cout << "===" << endl;
					}
				}
			}
		}
	}
	cout << "\n\n\n\n" << "acc = " << acc << endl;
	return 0;
}
