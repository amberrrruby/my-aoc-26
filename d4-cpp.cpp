#include <bits/stdc++.h>
#include <regex>
using namespace std;
#define all(x) (x).begin(), (x).end()
using ll = long long;

static vector<vector<string>> strings(9, vector<string>());
static char chars[6] = { 'r', 'o', 'y', 'g', 'b', 'v' };

void build(int len, string const& res, vector<string>& lst) {
	if (len == 0) {
		string cop = res;
		lst.push_back(cop);
		return;
	}

	for (char ch: chars) {
		string part = res;
		part += ch;
		build(len - 1, part, lst);
	}
}

void collect() {
	for (int i = 8; i >= 0; i--) {
		vector<string> lst;
		build(i, "", lst);
		strings[i] = lst;
	}
	// cout << "sanity check: " << endl;
	// for (int i = 8; i >= 0; i--) {
	// 	cout << "i = " << i << " strings[i].size() = " << strings[i].size() << endl;
	// }
}

bool is_pattern(string const& pat, string const& src) {
	int patlen = pat.size();
	int srclen = src.size();
	int idx = 0;
	while (idx < srclen) {
		if (src[idx] != '?' && pat[idx % patlen] != src[idx]) {
			return false;
		}
		idx++;
	}
	return true;
}

void part_1() {
	// ifstream fin("./test.txt");
	ifstream fin("./d4-input.txt");
	
	vector<string> insts; insts.reserve(4000);
	string tmp;
	unsigned long long acc{ 0ULL };

	while (fin >> tmp) {
		insts.push_back(tmp);
	}

	for (string const& seq: insts) {
		int len = 1;
		while (len <= 8) {
			vector<string> const& bin = strings[len];
			bool solved = false;
			for (string const& pat: bin) {
				if (is_pattern(pat, seq)) {
					solved = true;
					break;
				}
			}
			if (solved) {
				acc += len;
				break;
			}
			len++;
		}
	}

	cout << "done" << endl;
	cout << "acc = " << acc << endl;
}

void part_2() {
	// ifstream fin("./test.txt");
	ifstream fin("./d4-input.txt");
	
	string seq = "";
	string tmp;

	while (fin >> tmp) {
		seq += tmp;
	}

	int seqlen = seq.size();
	string pat;

	for (int len = 1; len < seqlen; len++) {
		bool valid = true;
		for (int start = 0; start < len && valid; start++) {
			for (int i = start + len; i < seqlen && valid; i += len) {
				// cout << start << " " << i << "; ";
				// cout << seq[i - len] << " " << seq[i] << endl;
				valid = seq[i - len] == '?'
					|| seq[i] == '?'
					|| seq[i - len] == seq[i];
			}
		}
		if (valid) {
			pat = seq.substr(0, len);
			for (int start = 0; start < len; start++) {
				char consensus = pat[start];
				for (int i = start + len; i < seqlen; i += len) {
					if (seq[i] != '?') {
						consensus = seq[i];
						break;
					}
				}
				pat[start] = consensus;
			}
			break;
		}
	}

	cout << "done" << endl;
	// cout << "pat = " << pat << endl;
	cout << "pat.size() = " << pat.size() << endl;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

	// collect();

	// part_1();
	cout << "=======" << endl;
	part_2();

	return 0;
}
