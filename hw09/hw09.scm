
(define (sum-while initial-x condition  add-to-x update-x)
	;    sum-while 1         '(< (* x x) 50) 'x  '(+ x 1)
	`(begin
		(define (f x total) 
		(if ,condition (f ,update-x (+ total ,add-to-x)) total))
		(f ,initial-x 0)))

(define (curry-cook formals body) 
  (if (null? formals) body
      `(lambda (,(car formals)) ,(curry-cook (cdr formals) body))
  ))

; peeling off the lambda layer makes the call like:
; ( (curry (car args))  (car (cdr args)) )
(define (curry-consume curry args)
  (if (null? args) curry
      (curry-consume (curry (car args)) (cdr args))))

(define-macro (switch expr options)
  (switch-to-cond (list 'switch expr options)))

(define (switch-to-cond switch-expr)
  (cons `cond
        (map (lambda (option)
               (cons `(equal? ,(car (cdr switch-expr)) ,(car option)) (cdr option)))
             (car (cdr (cdr switch-expr))))))
