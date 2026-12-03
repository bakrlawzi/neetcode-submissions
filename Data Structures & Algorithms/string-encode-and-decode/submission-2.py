class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in strs:
            encoded_string += i+"split"
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string =  s.split("split")[:-1]
        return decoded_string
