import Control.Applicative ((<|>))
import Data.Maybe (fromJust)

-- seed = "abcde"
-- passwordStart = 60
-- passwordLength = 8
-- seedLen = 5

seed = "rvjqnghc"
passwordStart = 1239
passwordLength = 16
seedLen = 8
terminate = passwordStart + passwordLength

theBigNumber = 100000000000000

isqrt :: Int -> Int
isqrt = floor . sqrt . fromIntegral -- for known-to-be integer outputs.

expr i n = 1 - 8 * seedLen - 8 * i + 8 * n
itRhs i n = (1 + (isqrt $ expr i n)) `div` 2

iRhs :: Int -> Int
iRhs n = (-1 + (ceiling . sqrt . fromIntegral $ (1 - 8 * seedLen + 8 * n))) `div` 2

square x = x * x

isOddSquare x =
    let sqrtx = isqrt x in
    x >= 0 && x == square sqrtx && sqrtx `mod` 2 == 1

solve :: Int -> Maybe Int
solve n
    | n <= seedLen = Just n
    | otherwise    =
        foldr (<|>) Nothing $ map (subsolve n) [1..(iRhs n)]


subsolve :: Int -> Int -> Maybe Int
-- instead of subsolve i n, this way I can curry it above
subsolve n i
    | not $ isOddSquare $ expr i n = Nothing
    | otherwise = solve $ 2 * itRhs i n - i


main :: IO ()
main = do
    let f x = do
            let ch = (seed !!) $  (fromJust $ solve x) - 1
            print ch
            return ch

    results <- mapM f $
        [passwordStart + theBigNumber .. terminate + theBigNumber - 1]

    putStrLn results
    -- like 3 or 4 times slower than Python?

