---
item_ids:
  - auroral:ender_bloom
  - auroral:aurora_ender_shard
navigation:
  title: 엔더 꽃
  icon: auroral:aurora_ender_shard
  parent: index.md
  position: 33
---

# <Color id="gold">엔더 꽃</Color>

<Column alignItems="center" fullWidth={true}>
  <ItemImage id="ender_bloom" scale="2" />

  엔더의 기운이 스민 오로라 꽃의 사촌입니다. 보랏빛을 띤 채 가만히 있지 못하며, 엔더 진주를 계속 얻을 수 있는 공급원입니다.
</Column>

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">만들기</Color>
</Column>

엔더 꽃은 저절로 생겨나지 않습니다. 만드는 방법은 다음과 같습니다:

1. 오로라가 떠 있는 동안 <ItemLink id="aurora_bloom" />을 찾거나 기르세요.
2. **엔더 진주**를 든 채 꽃을 우클릭하세요.
3. 꽃이 같은 성장 단계의 엔더 꽃으로 바뀌고 진주는 소모됩니다.

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">유지</Color>
</Column>

오로라 꽃과 달리 엔더 꽃은 **영원히 남습니다**. 해가 떠도 시들지 않고 오로라가 끝나도 그대로입니다.

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">성장 조건</Color>
</Column>

엔더 꽃은 다음 블록에 심어야만 성장 단계가 올라갑니다:

* <ItemLink id="shimmer_soil" />
* **엔드 돌**

다른 받침 블록에서도 죽지 않지만, 심었을 때의 성장 단계에 머뭅니다. 위의 블록에 심지 않으면 뼛가루도 효과가 없습니다.

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">수확하기</Color>
</Column>

엔더 꽃은 **어느** 단계에서 부수든 엔더 꽃 아이템 하나를 떨어뜨립니다(다시 심으면 항상 0단계부터 시작합니다).

3단계에서 부수면 다음 아이템도 **함께** 떨어뜨립니다:

* <ItemLink id="aurora_ender_shard" /> 하나
* **5% 확률**로 엔더 꽃 하나 더

<ItemImage id="minecraft:air" scale="0.25"/>
***

<Column alignItems="center" fullWidth={true}>
  ## <Color id="gold">오로라 엔더 조각</Color>
</Column>

<Row>
  <ItemImage id="aurora_ender_shard" />
  ### <Color id="aqua">재생 가능한 엔더 진주</Color>
</Row>

오로라 엔더 조각 두 개를 조합하면 다시 엔더 진주가 됩니다. 다 자란 엔더 꽃 농장은 엔더 진주를 계속 공급합니다.

<Recipe id="auroral:ender_pearl_from_shards" />
