
(define (fact n)
  (if (= n 0) 1 (* n (fact (- n 1)))))

(define (fact-exp n)
  (if (= n 0) 1 (list '* n (fact-exp (- n 1)))))

(define (fib n)
  (if (<= n 1) n (+ (fib (- n 2)) (fib (- n 1)))))

; A procedure that produces an expression which executes the fib number of input n
; An expression is a Scheme list
; fib-exp returns a list
(define (fib-exp n)
  (if (<= n 1) n 
      (list '+
         (fib-exp (- n 2)) 
         (fib-exp (- n 1))
      )))

(define (sum-while initial-x condition  add-to-x update-x)
	;    sum-while 1         '(< (* x x) 50) 'x  '(+ x 1)
	`(begin
		(define (f x total) 
		(if ,condition (f ,update-x (+ total ,add-to-x)) total))
		(f ,initial-x 0)))