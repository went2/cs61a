(define (ascending? s) 
  (define (inner s pre) 
    (if (null? s) 
        #t
        (if (< (car s) pre)
            #f
            (inner (cdr s) (car s))))
  )
  (if (null? s) #t (inner (cdr s) (car s)))
)

; (define (my-filter pred s) 
;   (define (inner s1 s2)
;     (if (null? s1)
;         s2
;         (if (pred (car s1))
;             (inner (cdr s1) (append s2 (list (car s1))))
;             (inner (cdr s1) s2))))
;   (inner s ()))

; better version with O(n)
; cons takes O(1) while append takes O(n)
(define (my-filter pred s)
  (cond ((null? s) '())
        ((pred (car s)) (cons (car s) (my-filter pred (cdr s))))
        (else (my-filter pred (cdr s)))))

;(interleave '(1 2 3) '(4 5 6)) should return (1 4 2 5 3 6).
;(interleave '(7 8 9 10) '(11 12)) should return (7 11 8 12 9 10).
(define (my-interleave lst1 lst2) 
  (define (inner l1 l2 acc)
    (cond ((and (null? l1) (null? l2)) acc)
          ((null? l1) (inner '() (cdr l2) (append acc (list (car l2)))))
          ((null? l2) (inner (cdr l1) '() (append acc (list (car l1)))))
          (else (inner (cdr l1) (cdr l2) 
                      (append (append acc (list (car l1))) (list (car l2)))
                  ))))
  (inner lst1 lst2 '())
)

; building the list using cons is most elegant way
; Think of the problem like: Take one from lst1, then interleave the rest, but swap the order of the lists for the next step
(define (interleave lst1 lst2)
  (cond ((null? lst1) lst2)
        ((null? lst2) lst1)
        (else (cons (car lst1)
                    (cons (car lst2)
                          (interleave (cdr lst1) (cdr lst2)))))))

; using a accumulator
(define (no-repeats2 s) 
  ; (member x s); return the rest of list s started with x or #f if x in s
  (define (reduce lst acc) 
          (cond ((null? lst) acc)
                (else (if (member (car lst) acc) 
                          (reduce (cdr lst) acc) 
                          (reduce (cdr lst) (append acc (list (car lst)))))))
  )
  (reduce s '())
)

; using filter, more general and elegant way
(define (no-repeats s)
  (cond ((null? s) '())
        ; concat current element and go on with the list without current element
        ; (not (= x (car s))): x not in s
        (else (cons (car s) 
                    (no-repeats (filter (lambda (x) (not (= x (car s)))) (cdr s)))))
  )
)
