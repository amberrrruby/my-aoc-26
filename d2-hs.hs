import Data.List (sort)

-- inputFilePath = "./test.txt"
inputFilePath = "./d2-input.txt"

type State = (String, Int, Int)

transition :: State -> Char -> State
transition (tape, ptr, acc) inst
    | (tape !! ptr) == inst = (tape, (ptr + 1) `mod` 6, acc + 1)
    | otherwise = transition (tape, ptr + 1, acc + 1) inst

part1 :: IO ()
part1 = do
    contents <- readFile inputFilePath
    let line = (lines contents) !! 0
    let tape = "oygbvroygbvr"
    let (_, _, acc) = foldl transition (tape, 0, 0) line
    print acc

-----------------------------------

-- Tape goes: roygbv roygbv...
-- We would want to prioritize:
-- r go to r, then v, then b ...
-- o go to o, then r, then v ...
-- ...
-- Since we start at R, we clump all the Rs together first,
-- then naturally all Vs should come next, then Bs etc.

data Color = R | V | B | G | Y | O
    deriving (Eq, Ord, Enum, Show, Read)

charToColor :: Char -> Color
charToColor 'r' = R
charToColor 'v' = V
charToColor 'b' = B
charToColor 'g' = G
charToColor 'y' = Y
charToColor 'o' = O

distance :: Color -> Color -> Int
distance a b
    | a == b = 6
    | otherwise = (fromEnum a - fromEnum b) `mod` 6

part2 :: IO ()
part2 = do
    contents <- readFile inputFilePath
    let line = (lines contents) !! 0
    let colors = sort $ map charToColor line
    let f (acc, state) inst = (acc + distance state inst, inst)
    let (acc, _) = foldl' f (0, R) colors
    print acc
