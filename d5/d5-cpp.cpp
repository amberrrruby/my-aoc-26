#include <bits/stdc++.h>
using namespace std;
#define all(x) (x).begin(), (x).end()
using ll = long long;

// typedef struct {
// 	int value;
// } Append;
//
// Append parseAppend(string_view const& src, int ptr) {
// 	// consume [
// 	//
// 	// consume ]
// }
//
// typedef struct {
// 	int value;
// } Mult;
//
// typedef struct {
// 	int value;
// } Div;
//
// typedef struct {
// 	int from;
// 	int to;
// } Replace;
//
// typedef struct {
// 	int dummy = 0;
// } DispOctal;
//
// typedef struct {
// 	int dummy = 0;
// } CutRight;

// [*9] [0->3] [/3] [*5] [5] [oct] [1->9] [9] [bksp]

// mult 9
// mult 5
// sub 0 to 3
// sub 1 to 9
// div 3
// append 5
// append 9
// octal
// cut right

unordered_set<int> obtained;

static auto m9 = [](int const x){ return x * 9; };
static auto m5 = [](int const x){ return x * 5; };
static auto s0t3 = [](int const x){
	string s = to_string(x);
	replace(all(s), '0', '3');
	return stoi(s);
};
static auto s1t9 = [](int const x){
	string s = to_string(x);
	replace(all(s), '1', '9');
	return stoi(s);
};
static auto d3 = [](int const x){ return x / 3; };
static auto a5 = [](int const x){ return x * 10 + 5; };
static auto a9 = [](int const x){ return x * 10 + 9; };
static auto oc = [](int const x){
	ostringstream o;
	o << std::oct << x;
	return stoi(o.str());
};
static auto cr = [](int const x){ return x / 10; };

void solve(int picked, int curr) {
	if (picked == 3) {
		obtained.insert(curr);
		return;
	}

	solve(picked + 1, m9(curr));
	solve(picked + 1, m5(curr));
	solve(picked + 1, s0t3(curr));
	solve(picked + 1, s1t9(curr));
	solve(picked + 1, d3(curr));
	solve(picked + 1, a5(curr));
	solve(picked + 1, a9(curr));
	solve(picked + 1, oc(curr));
	solve(picked + 1, cr(curr));
}

unordered_set<int> visited;

void solve_hard(int prev, int curr) {
	if (visited.contains(curr)) { return; }
	if (curr >= 10000) {
		obtained.insert(prev);
		return;
	}
	visited.insert(curr);
	obtained.insert(curr);

	solve_hard(curr, m9(curr));
	solve_hard(curr, m5(curr));
	solve_hard(curr, s0t3(curr));
	solve_hard(curr, s1t9(curr));
	solve_hard(curr, d3(curr));
	solve_hard(curr, a5(curr));
	solve_hard(curr, a9(curr));
	solve_hard(curr, oc(curr));
	solve_hard(curr, cr(curr));
}

void part_1() {
	// ifstream fin("./test.txt");
	// ifstream fin("./d5-input.txt");
	
	solve(0, 0);
	unsigned long long acc{ 0ULL };
	for (int const x: obtained) {
		acc += x;
	}
	cout << "done" << endl;
	cout << "acc = " << acc << endl;
}

void part_2() {
	// ifstream fin("./test.txt");
	// ifstream fin("./d5-input.txt");
	
	solve_hard(0, 0);
	unsigned long long acc{ 0ULL };
	for (int const x: obtained) {
		acc += x;
	}
	cout << "done" << endl;
	cout << "acc = " << acc << endl;
}


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

	// part_1();
	cout << "==========" << endl;
	part_2();

	return 0;
}
