
;; 以下几种构建list的方式等价

(define with-list
        (list
            (list 'a 'b)
            'c
            'd
            (list 'e)
        )
    )
    ; (draw with-list)  ; Uncomment this line to draw with-list

(define with-quote
        '(
            (a b)
            c
            d
            (e)
        )
    )
    ; (draw with-quote)  ; Uncomment this line to draw with-quote

(define first
    (cons 'a (cons 'b nil)))

(define with-cons
        (cons
            first
            (cons 'c (cons 'd (cons (cons 'e nil) nil)))
        )
    )
    (draw with-cons)  ; Uncomment this line to draw with-cons

;;; Return a list of pairs containing the elements of s.
    ;;;
    ;;; scm> (pair-up '(3 4 5 6 7 8))
    ;;; ((3 4) (5 6) (7 8))
    ;;; scm> (pair-up '(3 4 5 6 7 8 9))
    ;;; ((3 4) (5 6) (7 8 9))
    (define (pair-up s)
        (if (<= (length s) 3)
            ;; pair-up should always return a list of list
            ;; eg. (pair-up (list 2 3 4)) should return ((2 3 4)).
            ;; so there must be (list s) not just s
            (list s)
            (cons (list (car s) (car (cdr s))) (pair-up (cdr (cdr s))) )
        ))

    (expect (pair-up '(3 4 5 6 7 8)) ((3 4) (5 6) (7 8)) )
    (expect (pair-up '(3 4 5 6 7 8 9)) ((3 4) (5 6) (7 8 9)) )