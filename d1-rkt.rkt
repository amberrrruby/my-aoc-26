#lang racket

(define nums
  (call-with-input-file "./d1-input.txt"
    (lambda (contents)
      (for/list ([line (in-lines contents)])
        (string->number line)
        )
      )
  )
)
;; (displayln nums)

(define freq (make-hash))
(for ([x nums])
  (hash-set! freq x (+ 1 (hash-ref freq x 0)))
  )
(define freq-lst (hash->list freq))
;; (displayln freq-lst)

(define freq-asc
  (map car
       (sort freq-lst (lambda (f s) (< (cdr f) (cdr s))))
       )
  )
(define freq-desc
  (map car
      (sort freq-lst (lambda (f s) (> (cdr f) (cdr s))))
      )
  )
;; (displayln freq-asc)
;; (displayln freq-desc)

(printf "Most frequent 3: ~a\n" (foldl * 1 (take freq-desc 3)))
(printf "Least frequent 3: ~a\n" (foldl * 1 (take freq-asc 3)))
