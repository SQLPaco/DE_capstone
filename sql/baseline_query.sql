WITH MAIN AS
(
    SELECT
    A.member_id
    ,A.first_name || ' ' || A.last_name AS member_name
    ,COUNT(C.amount) AS transaction_count
    ,SUM(C.amount) AS total_transaction_amount

    FROM members A

        INNER JOIN accounts B
        ON A.member_id = B.member_id

        INNER JOIN transactions C
        ON B.account_id = C.account_id

    GROUP BY
    A.member_id
    ,A.first_name || ' ' || A.last_name
)
SELECT
member_id
,member_name
,transaction_count
,total_transaction_amount
,RANK() OVER(ORDER BY total_transaction_amount DESC) AS amount_rank

FROM MAIN
;
