<!-- Source: https://docs.luduvo.com/reference/types/vector/ -->

# vector

Type

```luau
declare extern type vector with
    read x: number
    read y: number
    read z: number
    read X: number
    read Y: number
    read Z: number
    read R: number
    read G: number
    read B: number
    read Magnitude: number
    read Unit: vector
    function Dot(self, other: vector): number
    function Lerp(self, other: vector, alpha: number): vector
    function Cross(self, other: vector): vector
    function __add(self, other: vector): vector
    function __sub(self, other: vector): vector
    function __unm(self): vector
    function __mul(self, other: vector | number): vector
    function __div(self, other: vector | number): vector
    function __idiv(self, other: vector | number): vector
end
```
