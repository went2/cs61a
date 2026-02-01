(define (square-expr term) `(* ,term ,term))

`(+ ,(square-expr `a) ,(square-expr `b))