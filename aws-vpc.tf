resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
  tags = { Name = "aws-main-vpc" }
}

resource "aws_vpn_gateway" "main" {
  vpc_id = aws_vpc.main.id
  amazon_side_asn = 64512
  tags = { Name = "aws-vpn-gateway" }
}